#!/usr/bin/env python3
"""Read Media Resolver's topic category folders into proposeTHAT video-study intake records.

Adapted from Media Resolver's ``by-category/`` output (``media-resolver.category-folders``
manifest plus one ``media-resolver.study-intake/v1`` intake.json per category, itself
adapted from ``proposethat.full-tool-intake/v1``).

    python3 tools/import_video_categories.py [--root <media-resolver-resources>] [--out <dir>] [--write] [--json]

Dry run by default: nothing is written anywhere. ``--write`` creates or updates one record
per video under ``intakes/video-study/records/`` plus ``intakes/video-study/index.json`` and
refreshes the living README section. Media Resolver data is only ever read: no file under
``--root`` is opened for writing, moved, or deleted. No network access.
"""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "intakes" / "video-study"
RECORD_SCHEMA = "proposethat.video-study-intake/v1"
INDEX_SCHEMA = "proposethat.video-study-index/v1"
MANIFEST_SCHEMA = "media-resolver.category-folders"
INTAKE_SCHEMA = "media-resolver.study-intake/v1"
GROUP = "Video study"
# Category ids Media Resolver's data/resource-categories.json ships with (1.0.0). Unknown ids
# are still accepted (the lists are editable there) but reported as warnings.
KNOWN_CATEGORIES = {
    "law": "Law", "coding": "Coding", "engineering": "Engineering (incl. Pineal research)",
    "hardware": "Hardware", "computer_software": "Computer software", "ai": "AI",
    "ui_design": "UI design", "ai_infrastructure": "AI infrastructure", "other": "Other",
}
ITEM_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$")
CATEGORY_ID = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")
HUMAN_FIELDS = ("study", "decision", "notes")  # owned by proposeTHAT reviewers; never overwritten


def default_root():
    run = os.environ.get("MEDIA_RESOLVER_RUN_ROOT") or os.path.join(Path.home(), ".nephew", "run")
    return Path(run) / "media-resolver-resources"


def platform_for(url):
    if not url:
        return "unknown"
    parts = urlsplit(url)
    host = (parts.hostname or "").lower().removeprefix("www.").removeprefix("m.")
    path = parts.path.lower()
    if host in ("youtube.com", "youtu.be", "music.youtube.com"):
        return "youtube_shorts" if path.startswith("/shorts/") else "youtube"
    for needle, name in (("instagram.com", "instagram"), ("threads.net", "threads"), ("threads.com", "threads"),
                         ("tiktok.com", "tiktok"), ("vimeo.com", "vimeo"), ("t.me", "telegram"),
                         ("telegram.me", "telegram")):
        if host == needle or host.endswith("." + needle):
            return name
    if host in ("x.com", "twitter.com", "mobile.twitter.com", "fxtwitter.com", "vxtwitter.com"):
        return "x"
    return host or "unknown"


def normalize_url(url):
    """Stable form of a source link so two saves of the same video collapse into one study."""
    if not url:
        return None
    p = urlsplit(url.strip())
    if p.scheme not in ("http", "https") or not p.hostname:
        return None
    host = p.hostname.lower().removeprefix("www.").removeprefix("m.")
    path = re.sub(r"/+$", "", p.path) or "/"
    query = ""
    if host in ("youtube.com", "music.youtube.com") and path == "/watch":
        v = parse_qs(p.query).get("v")
        query = "v=" + v[0] if v else ""
    elif host == "youtu.be":
        host, query, path = "youtube.com", "v=" + path.strip("/"), "/watch"
    if host == "twitter.com":
        host = "x.com"
    return "https://" + host + path + ("?" + query if query else "")


def sha256_hex(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def read_json(path):
    with open(path, "r", encoding="utf-8") as fh:  # read-only by construction
        return json.load(fh)


def load_store(root):
    """Read and validate manifest.json plus every <category>/intake.json. Returns (manifest, intakes, problems)."""
    root = Path(root)
    base = root / "by-category"
    problems = {"errors": [], "warnings": []}
    mpath = base / "manifest.json"
    if not mpath.is_file():
        problems["errors"].append("no category manifest at " + str(mpath) + " (Media Resolver has not built by-category/ yet; run its route-categories.mjs --write)")
        return None, {}, problems
    try:
        manifest = read_json(mpath)
    except (OSError, ValueError) as e:
        problems["errors"].append("manifest.json unreadable: " + str(e))
        return None, {}, problems
    if manifest.get("schema_id") != MANIFEST_SCHEMA:
        problems["errors"].append("manifest schema_id is " + repr(manifest.get("schema_id")) + ", expected " + MANIFEST_SCHEMA)
    if str(manifest.get("schema_version", "")).split(".")[0] != "1":
        problems["errors"].append("manifest schema_version " + repr(manifest.get("schema_version")) + " is not 1.x")
    if not isinstance(manifest.get("items"), list):
        problems["errors"].append("manifest has no items list")
    if problems["errors"]:
        return None, {}, problems
    if manifest.get("total") is not None and manifest["total"] != len(manifest["items"]):
        problems["warnings"].append("manifest total " + str(manifest["total"]) + " != " + str(len(manifest["items"])) + " items listed")
    cats = set((manifest.get("by_category") or {}).keys())
    for it in manifest["items"]:
        cats.update(it.get("folders") or [])
    intakes = {}
    for cat in sorted(cats):
        if not CATEGORY_ID.match(cat):
            problems["warnings"].append("skipped category with unsafe id " + repr(cat))
            continue
        if cat not in KNOWN_CATEGORIES:
            problems["warnings"].append("category " + cat + " is not one of the shipped nine; imported as-is")
        ipath = base / cat / "intake.json"
        if not ipath.is_file():
            problems["warnings"].append(cat + ": no intake.json (manifest only)")
            continue
        try:
            intake = read_json(ipath)
        except (OSError, ValueError) as e:
            problems["errors"].append(cat + "/intake.json unreadable: " + str(e))
            continue
        if intake.get("schema") != INTAKE_SCHEMA or intake.get("category") != cat or not isinstance(intake.get("entries"), list):
            problems["errors"].append(cat + "/intake.json: schema, category or entries mismatch")
            continue
        intakes[cat] = intake
    return manifest, intakes, problems


def collect(root):
    """Merge manifest items and intake entries into deduplicated video studies (read-only)."""
    root = Path(root)
    manifest, intakes, problems = load_store(root)
    stats = {"manifest_items": 0, "intake_entries": 0, "invalid": 0, "dup_by_item_id": 0, "dup_by_source_sha": 0}
    if manifest is None:
        return [], stats, problems
    by_item = {}
    for it in manifest["items"]:
        stats["manifest_items"] += 1
        iid = str(it.get("id") or "")
        if not ITEM_ID.match(iid):
            stats["invalid"] += 1
            problems["warnings"].append("manifest item with invalid id " + repr(iid) + " skipped")
            continue
        if iid in by_item:
            stats["dup_by_item_id"] += 1
            continue
        conf = it.get("confidence")
        if conf is not None and not (isinstance(conf, (int, float)) and 0 <= conf <= 1):
            problems["warnings"].append(iid + ": confidence " + repr(conf) + " out of range, dropped")
            conf = None
        primary = it.get("primary") or "other"
        folders = list(dict.fromkeys([primary] + list(it.get("folders") or [])))
        item_file = it.get("file") or (iid + ".json")
        sha = None
        fpath = root / "items" / Path(item_file).name
        try:
            sha = sha256_hex(fpath.read_bytes())
        except OSError:
            problems["warnings"].append(iid + ": items/" + fpath.name + " not readable; no item sha")
        by_item[iid] = {
            "item_id": iid, "title": it.get("title"), "source_url": it.get("source_url"),
            "shelf": it.get("shelf"), "created_at": it.get("created_at"), "primary": primary,
            "confidence": conf, "folders": folders,
            "matched": {k: sorted(set(v)) for k, v in (it.get("matched") or {}).items() if v},
            "item_file": "items/" + fpath.name, "item_sha256": sha, "intake_roles": {},
        }
    for cat, intake in intakes.items():
        for e in intake["entries"]:
            stats["intake_entries"] += 1
            eid = str(e.get("id") or "")
            iid = eid.removeprefix("media-resolver-")
            if iid not in by_item:
                stats["invalid"] += 1
                problems["warnings"].append(cat + ": intake entry " + repr(eid) + " not in manifest, skipped")
                continue
            rec = by_item[iid]
            if cat not in rec["folders"]:
                rec["folders"].append(cat)
            rec["intake_roles"][cat] = e.get("role") or "secondary"
            if e.get("matched_keywords"):
                rec["matched"][cat] = sorted(set(rec["matched"].get(cat, [])) | set(e["matched_keywords"]))
    # Second pass: two saves of one video (same normalized link) become one study.
    studies = {}
    for rec in by_item.values():
        norm = normalize_url(rec["source_url"])
        key = "src:" + sha256_hex(norm) if norm else "item:" + rec["item_id"]
        if key in studies:
            stats["dup_by_source_sha"] += 1
            studies[key]["items"].append(rec)
        else:
            studies[key] = {"source_norm": norm, "source_sha256": sha256_hex(norm) if norm else None, "items": [rec]}
    out = []
    for key, s in sorted(studies.items()):
        items = sorted(s["items"], key=lambda r: (-(r["confidence"] or 0), r["item_id"]))
        lead = items[0]
        # Prefer a real title over an archive placeholder such as "Saved youtube post · date".
        titled = [r for r in items if r["title"] and not r["title"].lower().startswith("saved ")]
        labels = list(dict.fromkeys(c for r in items for c in r["folders"]))
        matched = {}
        for r in items:
            for c, kws in r["matched"].items():
                matched[c] = sorted(set(matched.get(c, [])) | set(kws))
        rid = "video-" + (s["source_sha256"][:12] if s["source_sha256"] else sha256_hex("item:" + lead["item_id"])[:12])
        out.append({
            "id": rid,
            "title": (titled[0] if titled else lead)["title"] or lead["source_url"] or lead["item_id"],
            "source": {"url": lead["source_url"], "platform": platform_for(lead["source_url"]), "normalized_sha256": s["source_sha256"]},
            "category": lead["primary"], "labels": labels, "confidence": lead["confidence"],
            "matched_keywords": dict(sorted(matched.items())),
            "media_resolver": {
                "store": "media-resolver-resources",
                "items": [{"id": r["item_id"], "file": r["item_file"], "sha256": r["item_sha256"], "shelf": r["shelf"],
                           "primary": r["primary"], "created_at": r["created_at"]} for r in items],
                "manifest_generated_at": manifest.get("generated_at"),
                "categories_config_version": (manifest.get("categories_config") or {}).get("schema_version"),
            },
        })
    return out, stats, problems


def fingerprint(study):
    """Content hash that ignores when Media Resolver last rebuilt its manifest."""
    stable = json.loads(json.dumps(study))
    stable.get("media_resolver", {}).pop("manifest_generated_at", None)
    return sha256_hex(json.dumps(stable, sort_keys=True, ensure_ascii=False))


def build_record(study, existing, now):
    fp = fingerprint(study)
    rec = {
        "schema": RECORD_SCHEMA,
        "adapted_from": INTAKE_SCHEMA,
        "group": GROUP,
        **study,
        "category_label": KNOWN_CATEGORIES.get(study["category"], study["category"]),
        "current_state": "CAPTURED_AND_SORTED_NOT_STUDIED",
        "decision": {"state": "hold", "reason": "Imported from Media Resolver; not yet studied by proposeTHAT"},
        "next_test": "Read the Media Resolver dossier transcript and evidence, then record findings in an experiment record",
        "fingerprint_sha256": fp,
        "first_imported_at": now,
        "updated_at": now,
    }
    if existing:
        rec["first_imported_at"] = existing.get("first_imported_at", now)
        for f in HUMAN_FIELDS:
            if f in existing:
                rec[f] = existing[f]
        if existing.get("fingerprint_sha256") == fp:
            rec["updated_at"] = existing.get("updated_at", now)
            return rec, "unchanged"
        return rec, "update"
    return rec, "create"


def plan(root, out_dir, now=None):
    now = now or datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    out_dir = Path(out_dir)
    studies, stats, problems = collect(root)
    actions = []
    for s in studies:
        path = out_dir / "records" / (s["id"] + ".json")
        existing = None
        if path.is_file():
            try:
                existing = read_json(path)
            except (OSError, ValueError):
                problems["warnings"].append(path.name + ": existing record unreadable; would be replaced")
        rec, action = build_record(s, existing, now)
        actions.append({"action": action, "path": path, "record": rec})
    counts = {"create": 0, "update": 0, "unchanged": 0}
    for a in actions:
        counts[a["action"]] += 1
    by_cat = {}
    for a in actions:
        r = a["record"]
        c = by_cat.setdefault(r["category"], {"label": r["category_label"], "primary": 0, "also": 0})
        c["primary"] += 1
        for extra in r["labels"]:
            if extra != r["category"]:
                by_cat.setdefault(extra, {"label": KNOWN_CATEGORIES.get(extra, extra), "primary": 0, "also": 0})["also"] += 1
    index = {
        "schema": INDEX_SCHEMA, "group": GROUP,
        "source": "Media Resolver by-category/manifest.json + <category>/intake.json",
        "count": len(actions),
        "categories": dict(sorted(by_cat.items())),
        "entries": sorted(({"id": a["record"]["id"], "category": a["record"]["category"], "labels": a["record"]["labels"],
                            "platform": a["record"]["source"]["platform"], "title": a["record"]["title"],
                            "record": "records/" + a["record"]["id"] + ".json"} for a in actions),
                          key=lambda e: (e["category"], e["id"])),
    }
    return {"root": str(root), "out": str(out_dir), "now": now, "stats": stats, "counts": counts,
            "problems": problems, "actions": actions, "index": index}


def write(result):
    out = Path(result["out"])
    (out / "records").mkdir(parents=True, exist_ok=True)
    for a in result["actions"]:
        if a["action"] == "unchanged":
            continue
        tmp = a["path"].with_suffix(".json.tmp")
        tmp.write_text(json.dumps(a["record"], indent=2, ensure_ascii=False) + "\n")
        tmp.replace(a["path"])
    idx = out / "index.json"
    tmp = idx.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(result["index"], indent=2, ensure_ascii=False) + "\n")
    tmp.replace(idx)


def summary(result):
    s, c, p = result["stats"], result["counts"], result["problems"]
    lines = ["%s · root %s" % ("dry run (nothing written)" if not result.get("written") else "written to " + result["out"], result["root"]),
             "manifest items %d · intake entries %d · invalid %d · duplicates by item id %d · by source sha %d" % (
                 s["manifest_items"], s["intake_entries"], s["invalid"], s["dup_by_item_id"], s["dup_by_source_sha"]),
             "video studies %d · create %d · update %d · unchanged %d" % (result["index"]["count"], c["create"], c["update"], c["unchanged"])]
    for cat, v in result["index"]["categories"].items():
        lines.append("  %-18s primary %d · also %d" % (cat, v["primary"], v["also"]))
    for e in p["errors"]:
        lines.append("ERROR: " + e)
    for w in p["warnings"]:
        lines.append("warning: " + w)
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", type=Path, default=None, help="Media Resolver resources dir (contains by-category/ and items/)")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="proposeTHAT intake dir (default intakes/video-study)")
    ap.add_argument("--write", action="store_true", help="create/update records; default is a dry run")
    ap.add_argument("--json", action="store_true", help="print the plan as JSON")
    args = ap.parse_args(argv)
    root = args.root or default_root()
    out = args.out.resolve()
    if Path(root).resolve() in [out, *out.parents]:
        ap.exit(2, "FAIL: --out must not be inside the Media Resolver store\n")
    result = plan(root, out)
    result["written"] = False
    if result["problems"]["errors"]:
        print(summary(result), file=sys.stderr)
        return 2
    if args.write:
        write(result)
        result["written"] = True
        if out == DEFAULT_OUT.resolve():
            try:
                from tools import build_inventory
            except ModuleNotFoundError:
                import build_inventory
            # Only the Video study section; the experiment inventory keeps its own --write/--check.
            build_inventory.refresh_video_section()
    if args.json:
        print(json.dumps({k: v for k, v in result.items() if k != "actions"} | {"actions": [
            {"action": a["action"], "id": a["record"]["id"], "category": a["record"]["category"]} for a in result["actions"]]},
            indent=2, ensure_ascii=False, default=str))
    else:
        print(summary(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
