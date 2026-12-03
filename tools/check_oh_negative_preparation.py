#!/usr/bin/env python3
"""Check preparation declarations; never install, execute or qualify a receiver.

This supplements the existing Oh Negative source compiler. It checks the proposal
relationships the compiler cannot know, while the owner compiler remains the
authority for source composition. Capability baselines are reviewed source facts,
keyed by revision; refreshing the owner requires refreshing this comparison too.
"""
import argparse
from datetime import date
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys


ROOT = Path(__file__).resolve().parents[1]
SHA = re.compile(r"[0-9a-f]{40}\Z")
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\Z")
PARTITIONS = ["identity", "appearance", "layout", "behavior", "function", "distribution"]
CAPABILITY_BASELINES = {
    "1d2cbb80942b20a0698efee3aaf248068740ad7c": {
        "cinematic/01-physics": {"spring-acceleration", "spring-step", "contact-position", "contact-velocity"},
        "cinematic/02-materials": {"water-initialize", "water-impulse", "water-advance", "water-resize", "water-pixels", "water-stat"},
        "cinematic/03-cinematography": {"refraction", "fresnel"},
        "cinematic/04-motion": {"morph-retarget", "scene-measure", "scene-frame"},
        "cinematic/05-behavior-emotion": {"preferred-context", "advance-morph", "read-morph"},
        "cinematic/06-pixel-intelligence": {"field-publish", "field-stats"},
        "cinematic/07-sound-frequency": {"eq-initialize", "eq-gain", "eq-bypass", "eq-process"},
    }
}
# Reviewed mirror matrix blob 3664c7694e75485301412c35f3cb50de60224d47 at 6b2bd9f24a9e44aa7c79dc340e2ad328bab28a82.
CAPABILITY_BASELINES["6b2bd9f24a9e44aa7c79dc340e2ad328bab28a82"] = {
    "cinematic/01-physics": {"spring-acceleration", "spring-step", "contact-position", "contact-velocity"},
    "cinematic/02-materials": {"water-initialize", "water-impulse", "water-advance", "water-resize", "water-pixels", "water-stat"},
    "cinematic/03-cinematography": {"refraction", "fresnel"},
    "cinematic/04-motion": {"morph-retarget", "scene-measure", "scene-frame"},
    "cinematic/05-behavior-emotion": {"preferred-context", "advance-morph", "read-morph"},
    "cinematic/06-pixel-intelligence": {"field-publish", "field-stats"},
    "cinematic/07-sound-frequency": {"eq-initialize", "eq-gain", "eq-bypass", "eq-process"},
}
DONOR_REPOSITORY_BASELINES = {
    "6b2bd9f24a9e44aa7c79dc340e2ad328bab28a82": "https://github.com/marvelousempire/act-v5",
    "1d2cbb80942b20a0698efee3aaf248068740ad7c": "https://github.com/marvelousempire/act-v5",
}

# Exact merged mirror proposal pins; source merge is not receiving.
MERGED_CANDIDATE_BASELINES = {
    "6b2bd9f24a9e44aa7c79dc340e2ad328bab28a82": {
        8: ("0efcb0021aacde7ea7dc36f6315f63e4f17bd11a", "e8c5780e18e172d77eb67aabe1b93ce29c8c463e"),
        9: ("7b3b2b60d385353ffc68ce5cd0cb23aa5e2bd2c2", "e8c5780e18e172d77eb67aabe1b93ce29c8c463e"),
        10: ("0d662d82f0aa330de9974e1677134d4974c31005", "e8c5780e18e172d77eb67aabe1b93ce29c8c463e"),
        11: ("f08b406b4099ec57e0494424aa4e930260ad28d3", "e8c5780e18e172d77eb67aabe1b93ce29c8c463e"),
    },
}

class PreparationError(ValueError):
    """A source declaration is missing, inconsistent or overclaims evidence."""


def require(condition, message):
    if not condition:
        raise PreparationError(message)


def text(value, label):
    require(isinstance(value, str) and bool(value.strip()), f"{label}: expected nonempty text")
    return value


def strings(value, label):
    require(isinstance(value, list) and bool(value), f"{label}: expected a nonempty list")
    for item in value:
        text(item, label)
    require(len(set(value)) == len(value), f"{label}: duplicate values")
    return value


def records(value, label):
    require(isinstance(value, list) and bool(value), f"{label}: expected a nonempty list")
    require(all(isinstance(item, dict) for item in value), f"{label}: expected object entries")
    return value


def object_at(value, key):
    result = value.get(key)
    require(isinstance(result, dict), f"{key}: expected an object")
    return result


def unique_by_id(items, label):
    ids = [text(item.get("id"), label + ".id") for item in items]
    require(len(ids) == len(set(ids)), f"{label}: duplicate identities")
    return set(ids)


def json_object(path):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, f"{path.name}: duplicate JSON key {key}")
            result[key] = value
        return result
    try:
        value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=pairs,
                           parse_constant=lambda value: (_ for _ in ()).throw(PreparationError(f"Invalid JSON constant: {value}")))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise PreparationError(f"Cannot read {path}: {error}") from error
    require(isinstance(value, dict), f"{path.name}: expected a JSON object")
    return value


def local_reference(packet, value, label):
    """References may reach the containing intake, but never escape it."""
    value = text(value, label)
    relative = PurePosixPath(value)
    require(not relative.is_absolute() and "\\" not in value, f"{label}: unsafe path")
    candidate = packet / value
    require(candidate.resolve().is_relative_to(packet.parent.resolve()), f"{label}: path escapes the intake")
    current = candidate
    while current != packet.parent:
        require(not current.is_symlink(), f"{label}: symlink is not a source reference")
        if current == current.parent:
            break
        current = current.parent
    require(candidate.is_file(), f"{label}: missing file {value}")
    return candidate


def source_only(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key in {"installed", "production_accepted", "five_star_complete", "runtime_verified", "receiver_verified"}:
                require(item is False, f"{key}: source preparation cannot claim runtime completion")
            if key == "registered_order":
                require(item is None, "registered_order: preparation is not a registered delivery order")
            source_only(item)
    elif isinstance(value, list):
        for item in value:
            source_only(item)


def scan_files(packet):
    require(packet.is_dir() and not packet.is_symlink(), "packet must be a real directory")
    for directory, folders, files in os.walk(packet, followlinks=False):
        for name in folders + files:
            path = Path(directory) / name
            require(not path.is_symlink(), f"symlink refused: {path.relative_to(packet)}")
            mode = path.stat().st_mode
            require(stat.S_ISDIR(mode) or stat.S_ISREG(mode), f"nonregular source refused: {path.name}")
            if stat.S_ISREG(mode):
                require(path.stat().st_size <= 2_000_000, f"oversize source: {path.name}")


def check_node(folder, expected_id, kind, source, expected_children, all_ids, all_targets):
    node = json_object(folder / "node.json")
    allowed = {"schema", "id", "kind", "source", "children", "targets", "input", "output", "recovery", "vendor"}
    require(set(node) <= allowed, f"{expected_id}: unknown source-node fields")
    require(node.get("schema") == "oh-negative.source-node/v1", f"{expected_id}: wrong owner node schema")
    require(node.get("id") == expected_id and expected_id not in all_ids, f"{expected_id}: wrong or duplicate node identity")
    all_ids.add(expected_id)
    require(node.get("kind") == kind and node.get("source") == source, f"{expected_id}: wrong node kind or source")
    for field in ("input", "output", "recovery"):
        text(node.get(field), expected_id + "." + field)
    children = node.get("children")
    require(isinstance(children, list) and all(isinstance(child, dict) for child in children), f"{expected_id}: invalid children")
    child_folders, names = [], []
    for child in children:
        require(set(child) == {"name", "folder", "required", "inline"}, f"{expected_id}: invalid child fields")
        require(isinstance(child["name"], str) and NAME.fullmatch(child["name"]), f"{expected_id}: unsafe child name")
        require(isinstance(child["folder"], str) and NAME.fullmatch(child["folder"]), f"{expected_id}: unsafe child folder")
        require(child["required"] is True and child["inline"] is False, f"{expected_id}: prepared children must be required and noninline")
        child_folders.append(child["folder"])
        names.append(child["name"])
    require(len(set(child_folders)) == len(child_folders) and len(set(names)) == len(names), f"{expected_id}: duplicate children")
    require(set(child_folders) == set(expected_children), f"{expected_id}: child declarations do not match slice definitions")
    actual_folders = {path.name for path in folder.iterdir() if path.is_dir()}
    require(actual_folders == set(expected_children), f"{expected_id}: undeclared or missing child folder")
    targets = strings(node.get("targets"), expected_id + ".targets")
    require(len(targets) == 1, f"{expected_id}: one prepared source must have one target")
    for target in targets:
        parts = target.split("/")
        require(len(parts) > 1 and parts[0] == "cartridge" and all(NAME.fullmatch(part) for part in parts), f"{expected_id}: unsafe cartridge target")
        require(target != "cartridge/assembly.generated.json" and target not in all_targets, f"{expected_id}: duplicate or reserved target")
        all_targets.add(target)
    for filename in ("README.md", "Makefile", "build.be.md", source):
        try:
            content = (folder / filename).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            raise PreparationError(f"{expected_id}: missing or unreadable {filename}") from error
        text(content, expected_id + "/" + filename)
        if filename == "Makefile":
            require(all(re.search(r"^" + action + r":", content, re.M) for action in ("check", "compile")), f"{expected_id}: Makefile needs check and compile")
        if filename == "build.be.md":
            require("ASKED:" in content and "EVIDENCE:" in content, f"{expected_id}: build instructions need ASKED and EVIDENCE")
    return node


def check_packet(packet):
    packet = Path(packet).absolute()
    scan_files(packet)
    data = json_object(packet / "preparation.json")
    require(data.get("schema") == "proposethat.oh-negative-preparation/v1", "wrong preparation schema")
    identity = text(data.get("id"), "id")
    require(NAME.fullmatch(identity), "unsafe preparation identity")
    require(data.get("scope") == "source-preparation", "scope must remain source-preparation")
    source_only(data)
    require(data.get("primary_target") == "Oh Negative", "primary target must be Oh Negative")
    require("ACT V5" in strings(data.get("supported_targets"), "supported_targets"), "ACT V5 support is missing")
    try:
        date.fromisoformat(data.get("reviewed_at", ""))
    except (TypeError, ValueError) as error:
        raise PreparationError("reviewed_at: expected an ISO date") from error
    local_reference(packet, data.get("intent_ref"), "intent_ref")
    owner = object_at(data, "owner_source")
    revision = text(owner.get("revision"), "owner_source.revision")
    require(SHA.fullmatch(revision), "owner_source.revision: expected a pinned 40-character commit")
    require(revision in CAPABILITY_BASELINES, "owner source revision needs a reviewed capability baseline")
    require(owner.get("refresh_before_receiving") is True, "owner source must be refreshed before receiving")
    for key in ("repository", "canonical_repository", "verification", "canonical_state"):
        text(owner.get(key), "owner_source." + key)
    paths = strings(owner.get("paths"), "owner_source.paths")
    require({"server/src/compiler/anatomy.rs", "docs/25-frequency-cartridge-compiler.md", "docs/13-frequency-node-panel.md", "settings/manifest.json", "capabilities/cinematic/micro-slice-matrix.csv"} <= set(paths), "owner source references omit a required contract")
    require(data.get("settings_partitions") == PARTITIONS, "settings partitions differ from the qualified owner")
    recommendations = json_object(local_reference(packet, data.get("recommendations_path"), "recommendations_path"))
    require(recommendations.get("parent_id") == identity, "recommendations belong to a different preparation")
    recommendation_items = records(recommendations.get("recommendations"), "recommendations")
    recommendation_ids = unique_by_id(recommendation_items, "recommendations")
    source_only(recommendations)
    recommendation_preparation = object_at(recommendations, "preparation")
    require(recommendation_preparation.get("primary_target") == "Oh Negative" and "ACT V5" in strings(recommendation_preparation.get("supported_targets"), "recommendations.preparation.supported_targets"), "recommendation preparation targets differ")
    require(recommendation_preparation.get("state") == "source-preparation" and recommendation_preparation.get("receiver_verified") is False, "recommendation preparation cannot claim receiving proof")
    require(recommendation_preparation.get("manifest") == packet.name + "/preparation.json", "recommendation preparation points to a different packet")
    slices = records(data.get("slices"), "slices")
    slice_ids = unique_by_id(slices, "slices")
    folders = [text(item.get("folder"), "slice.folder") for item in slices]
    require(all(NAME.fullmatch(folder) for folder in folders) and len(set(folders)) == len(folders), "unsafe or duplicate slice folders")
    node_ids, targets, covered_recommendations = set(), set(), set()
    check_node(packet, identity + ".preparation", "source-preparation", "preparation.json", folders, node_ids, targets)
    for item in slices:
        slice_id = item["id"]
        require(NAME.fullmatch(slice_id), "unsafe slice identity")
        declared_refs = set(strings(item.get("recommendation_ids"), slice_id + ".recommendation_ids"))
        require(declared_refs <= recommendation_ids, f"{slice_id}: unknown recommendation reference")
        covered_recommendations |= declared_refs
        folder = packet / item["folder"]
        spec = json_object(folder / "slice.json")
        source_only(spec)
        require(spec.get("schema") == "proposethat.prepared-microslice/v1" and spec.get("id") == slice_id, f"{slice_id}: wrong contract schema or identity")
        require(set(strings(spec.get("recommendation_ids"), slice_id + ".recommendation_ids")) == declared_refs, f"{slice_id}: inconsistent recommendation references")
        require(spec.get("primary_target") == "Oh Negative" and "ACT V5" in strings(spec.get("supported_targets"), slice_id + ".supported_targets"), f"{slice_id}: target preparation was downgraded")
        require(spec.get("state") == "prepared-contract" and spec.get("runtime_verified") is False, f"{slice_id}: contract cannot claim runtime proof")
        for field in ("title", "refusal", "recovery", "acceptance"):
            text(spec.get(field), slice_id + "." + field)
        for field in ("owners", "inputs", "outputs", "settings", "dependencies"):
            strings(spec.get(field), slice_id + "." + field)
        frequency = object_at(spec, "particular_frequency")
        require(frequency.get("identity") == slice_id and "coordinates" in frequency and frequency["coordinates"] is None, f"{slice_id}: Particular Frequency identity or unallocated coordinates differ")
        text(frequency.get("allocation"), slice_id + ".particular_frequency.allocation")
        node = check_node(folder, slice_id, "prepared-microslice", "slice.json", [], node_ids, targets)
        require(node["input"] == "; ".join(spec["inputs"]) and node["output"] == "; ".join(spec["outputs"]) and node["recovery"] == spec["recovery"], f"{slice_id}: compiler node differs from slice contract")
    require(covered_recommendations == recommendation_ids, "slice definitions do not cover every original recommendation")
    for recommendation in recommendation_items:
        expected = {item["id"] for item in slices if recommendation["id"] in item["recommendation_ids"]}
        actual = set(strings(recommendation.get("microslice_ids"), recommendation["id"] + ".microslice_ids"))
        require(actual == expected, f"{recommendation['id']}: recommendation and slice mappings disagree")
        require(recommendation.get("preparation_ref") == packet.name + "/preparation.json", f"{recommendation['id']}: preparation reference differs")
    composition = object_at(data, "composition")
    book = object_at(composition, "book")
    identities = [text(book.get("id"), "composition.book.id")]
    text(book.get("title"), "composition.book.title")
    if "pages" in composition:
        require("page" not in composition and "cards" not in composition, "ambiguous page declarations")
        pages = records(composition["pages"], "composition.pages")
    else:
        page = object_at(composition, "page")
        pages = [dict(page, cards=composition.get("cards"))]
    cards = []
    for page in pages:
        identities.append(text(page.get("id"), "composition.page.id"))
        text(page.get("title"), "composition.page.title")
        page_cards = records(page.get("cards"), "composition.cards")
        require(len(page_cards) == 5, "prepared page needs its five cue cards")
        cards.extend(page_cards)
    identities.extend(unique_by_id(cards, "cards"))
    require(len(set(identities)) == len(identities), "book, page and cards must have distinct identities")
    referenced, reference_count = set(), 0
    for card in cards:
        text(card.get("title"), "card.title")
        refs = strings(card.get("slices"), "card.slices")
        require(set(refs) <= slice_ids, "card references an unknown slice identity")
        referenced |= set(refs)
        reference_count += len(refs)
    require(referenced == slice_ids, "cue cards do not reference every slice definition")
    counts = object_at(composition, "counts")
    expected_counts = {"slice_definitions": len(slice_ids), "slice_references": reference_count, "mounted_instances": 0, "verified_executions": 0}
    require(counts == expected_counts and all(type(value) is int for value in counts.values()), "composition counts conflate definitions, references or runtime evidence")
    reviews = records(data.get("capability_reviews"), "capability_reviews")
    baseline = CAPABILITY_BASELINES[revision]
    require(unique_by_id(reviews, "capability_reviews") == set(baseline), "capability review omits or changes an owner group")
    donor_ids = set()
    for review in reviews:
        capability = review["id"]
        require(review.get("donor_repository") == DONOR_REPOSITORY_BASELINES[revision], f"{capability}: donor repository differs from the reviewed baseline")
        require(review.get("disposition") in {"reuse", "adapt", "blocked", "not-applicable"}, f"{capability}: missing applicability decision")
        require(review.get("runtime_state") == "unverified", f"{capability}: source declaration cannot claim receiving")
        for field in ("title", "reason", "planned_use", "next_proof"):
            text(review.get(field), capability + "." + field)
        expected_ref = owner["repository"].rstrip("/") + "/blob/" + revision + "/capabilities/" + capability + "/node.json"
        require(review.get("source_ref") == expected_ref, f"{capability}: source reference is not the reviewed owner revision")
        donors = records(review.get("source_slices"), capability + ".source_slices")
        ids = unique_by_id(donors, capability + ".source_slices")
        require(ids == baseline[capability] and not ids & donor_ids, f"{capability}: missing, changed or duplicate source slices")
        donor_ids |= ids
        for donor in donors:
            for field in ("donor_path", "symbol"):
                text(donor.get(field), donor["id"] + "." + field)
            require(isinstance(donor.get("donor_blob"), str) and SHA.fullmatch(donor["donor_blob"]), f"{donor['id']}: missing pinned donor blob")
            require(donor.get("state") == "source located; receiving pending", f"{donor['id']}: donor receiving remains pending")
    for candidate in records(data.get("candidate_reviews"), "candidate_reviews"):
        require(type(candidate.get("pr")) is int and candidate["pr"] > 0 and isinstance(candidate.get("revision"), str) and SHA.fullmatch(candidate["revision"]), "candidate review needs a pinned source proposal")
        require(candidate.get("disposition") == "review-before-receiving", "candidate is not an accepted receiver")
        if candidate.get("state") == "merged-source":
            pin = MERGED_CANDIDATE_BASELINES.get(revision, {}).get(candidate["pr"])
            require(pin == (candidate["revision"], candidate.get("merge_revision")), "merged source candidate needs exact reviewed pins")
        else:
            require(candidate.get("state") == "open-draft", "candidate is not an accepted receiver")
        text(candidate.get("title"), "candidate.title")
        text(candidate.get("gap"), "candidate.gap")
    boundaries = object_at(data, "boundaries")
    for key in ("engine", "surface", "intelligence", "placement", "settings", "identity", "assembly", "data"):
        text(boundaries.get(key), "boundaries." + key)
    receiving = object_at(data, "receiving")
    require({"oh_negative", "act_v5", "registered_order", "installed", "production_accepted", "five_star_complete"} <= set(receiving), "receiving evidence boundaries are missing")
    for key, value in receiving.items():
        if key not in {"registered_order", "installed", "production_accepted", "five_star_complete"}:
            require(value == "unverified", f"receiving.{key}: source preparation cannot claim receiving proof")
    text(data.get("next_proof"), "next_proof")
    return {"id": identity, "slices": len(slice_ids), "references": reference_count,
            "recommendations": len(recommendation_ids), "capability_groups": len(reviews), "donor_slices": len(donor_ids)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet", type=Path, help="prepared anatomy directory; otherwise discover repository packets")
    args = parser.parse_args(argv)
    packets = [args.packet] if args.packet else sorted(path.parent for base in ("intakes", "experiments") for path in (ROOT / base).glob("*/oh-negative/preparation.json"))
    try:
        require(bool(packets), "no Oh Negative preparation packets found")
        for packet in packets:
            summary = check_packet(packet)
            print(f"PASS: {summary['id']}: {summary['slices']} slice definitions, {summary['references']} references, "
                  f"{summary['recommendations']} recommendations, {summary['capability_groups']} capability groups, "
                  f"{summary['donor_slices']} donor declarations; source preparation only; installed=false; receiving=unverified")
    except PreparationError as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
