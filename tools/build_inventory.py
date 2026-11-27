#!/usr/bin/env python3
"""Regenerate the living proposeTHAT inventory from experiment folders, without network access."""
import argparse
import json
from collections import Counter
from pathlib import Path

try:
    from tools.recommendations_index import scan_recommendations, recommendations_table, recommendations_payload
except ModuleNotFoundError:
    from recommendations_index import scan_recommendations, recommendations_table, recommendations_payload

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- PROPOSETHAT-INVENTORY:START -->"
END = "<!-- PROPOSETHAT-INVENTORY:END -->"
FILES = ("manifest.json", "README.md", "review.md", "Makefile")

def category(kind, slug):
    s = (str(kind or "") + " " + slug).lower()
    if any(t in s for t in ("llm", "model", "qwen", "penclaw", "quant")): return "Models"
    if any(t in s for t in ("security", "pentest", "cyber")): return "Security"
    if any(t in s for t in ("design", "ui", "artcraft", "creative")): return "Design & media"
    if any(t in s for t in ("game", "rom")): return "Games"
    if any(t in s for t in ("communication", "raven", "meshtastic")): return "Communications"
    if "skill" in s: return "Skills"
    return "Tools & applications"

def scan(root=ROOT):
    entries = []
    errors = []
    for folder in sorted((root / "experiments").iterdir()):
        if not folder.is_dir() or folder.name.startswith("."):
            continue
        missing = [name for name in FILES if not (folder / name).is_file()]
        record = root / "records" / (folder.name + ".v2.json")
        if not record.is_file():
            missing.append("records/" + record.name)
        if missing:
            errors.append(folder.name + ": missing " + ", ".join(missing))
            continue
        try:
            m = json.loads((folder / "manifest.json").read_text())
            r = json.loads(record.read_text())
        except (OSError, ValueError) as e:
            errors.append(folder.name + ": malformed JSON: " + str(e))
            continue
        if m.get("id") != folder.name or m.get("schema") != "proposethat.experiment/v1":
            errors.append(folder.name + ": manifest identity/schema mismatch")
        if r.get("identity", {}).get("id") != folder.name or r.get("schema") != "proposethat.research-record/v2":
            errors.append(folder.name + ": v2 identity/schema mismatch")
        if not m.get("review_date") or not m.get("upstream", {}).get("url"):
            errors.append(folder.name + ": missing review date or primary source URL")
        receipts = r.get("receipts", {})
        if any(key not in receipts for key in ("source", "installed", "running", "tested", "benchmarked", "production_changed")):
            errors.append(folder.name + ": missing evidence categories")
        installed = receipts.get("installed", {}).get("state") == "verified"
        if (m.get("installed") is True) != installed:
            errors.append(folder.name + ": manifest and receipt disagree on installation")
        entries.append({
            "id": folder.name,
            "category": category(m.get("kind"), folder.name),
            "kind": m.get("kind") or r.get("identity", {}).get("kind") or "unknown",
            "source": m.get("upstream", {}).get("url", ""),
            "review_date": m.get("review_date", ""),
            "decision": r.get("decision", {}).get("state", "hold"),
            "installed": installed,
            "tested": receipts.get("tested", {}).get("state") == "verified",
            "folder": "experiments/" + folder.name + "/",
            "record": "records/" + folder.name + ".v2.json",
        })
    # No research record may remain invisible because its experiment folder vanished.
    for record_file in sorted((root / "records").glob("*.v2.json")):
        slug = record_file.name.removesuffix(".v2.json")
        if not (root / "experiments" / slug).is_dir():
            errors.append(slug + ": orphan v2 record has no experiment folder")
    # The index must never silently drop a previously filed source.
    if errors: raise ValueError("\n".join(errors))
    if not entries: raise ValueError("no experiments found")
    return entries

def table(entries, prefix=""):
    cats = Counter(e["category"] for e in entries)
    lines = [
        "## Living inventory — generated from source folders",
        "",
        "**" + str(len(entries)) + " experiments** across " + str(len(cats)) + " categories. Entries are based on actual folder manifests and matching 13-section records, not a manually curated shortlist.",
        "",
        "Source records do **not** prove installation, performance, ACT V5 delivery or physical machine readiness.",
        "",
        "| Category | Experiment | Source | Decision | Installed | Tested |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for e in sorted(entries, key=lambda x: (x["category"], x["id"])):
        label = e["id"].replace("-", " ")
        src = e["source"].replace("|", "%7C").replace(")", "%29")
        lines.append("| " + e["category"] + " | [" + label + "](" + prefix + e["folder"] + ") · [record](" + prefix + e["record"] + ") | [upstream](" + src + ") | " + e["decision"].upper() + " | " + ("Verified" if e["installed"] else "Unverified") + " | " + ("Verified" if e["tested"] else "Unverified") + " |")
    lines.extend(["", "[Machine-readable inventory](" + prefix + "inventory/experiments.json) · [Research method](" + prefix + "docs/RESEARCH-AND-PROVING-ENGINE-V2.md)", "",
                  "This section is maintained by `python3 tools/build_inventory.py --write`. Do not edit its rows by hand. `--check` fails on missing files, missing v2 records or out-of-date output."])
    return "\n".join(lines) + "\n"

VIDEO_START = "<!-- PROPOSETHAT-VIDEO-STUDY:START -->"
VIDEO_END = "<!-- PROPOSETHAT-VIDEO-STUDY:END -->"

def video_study_table(root=ROOT):
    """Separate 'Video study' group from intakes/video-study/index.json; the experiment categories above are unchanged."""
    path = root / "intakes" / "video-study" / "index.json"
    lines = ["## Video study — Media Resolver category intake", ""]
    data = None
    if path.is_file():
        try:
            data = json.loads(path.read_text())
        except ValueError as e:
            raise ValueError("intakes/video-study/index.json: malformed JSON: " + str(e))
        if data.get("schema") != "proposethat.video-study-index/v1":
            raise ValueError("intakes/video-study/index.json: schema mismatch")
    if not data or not data.get("count"):
        lines.append("No videos imported yet. Run `python3 tools/import_video_categories.py` (dry run) then `--write`. See [intakes/video-study/README.md](intakes/video-study/README.md).")
    else:
        lines += ["**" + str(data["count"]) + " videos** captured and sorted by Media Resolver, not yet studied. This group is separate from the experiment categories above.", "",
                  "| Category | Primary | Also labelled |", "| --- | --- | --- |"]
        for cid, v in sorted(data.get("categories", {}).items()):
            lines.append("| " + str(v.get("label", cid)).replace("|", "/") + " | " + str(v.get("primary", 0)) + " | " + str(v.get("also", 0)) + " |")
        lines += ["", "[Video study index](intakes/video-study/index.json) · [How it is imported](intakes/video-study/README.md)"]
    return "\n".join(lines) + "\n"

def with_video_section(readme, root=ROOT):
    section = VIDEO_START + "\n" + video_study_table(root) + VIDEO_END
    if VIDEO_START in readme or VIDEO_END in readme:
        if readme.count(VIDEO_START) != 1 or readme.count(VIDEO_END) != 1 or readme.index(VIDEO_START) > readme.index(VIDEO_END):
            raise ValueError("README has invalid video study markers")
        return readme[:readme.index(VIDEO_START)] + section + readme[readme.index(VIDEO_END) + len(VIDEO_END):]
    return readme.rstrip() + "\n\n" + section + "\n"

def refresh_video_section(root=ROOT):
    """Update only the Video study README section; works even when experiment folders fail --check."""
    path = root / "README.md"
    old = path.read_text()
    new = with_video_section(old, root)
    if new != old:
        path.write_text(new)
    return new != old

def generate(root=ROOT):
    entries = scan(root)
    children = scan_recommendations(root, entries)
    payload = json.dumps({"schema": "proposethat.living-inventory/v1",
                          "source": "experiments/*/manifest.json + records/*.v2.json",
                          "count": len(entries), "categories": dict(sorted(Counter(e["category"] for e in entries).items())),
                          "entries": entries}, indent=2, ensure_ascii=False) + "\n"
    readme_path = root / "README.md"
    readme = readme_path.read_text()
    section = START + "\n" + table(entries) + END
    child_start = "<!-- PROPOSETHAT-RECOMMENDATIONS:START -->"
    child_end = "<!-- PROPOSETHAT-RECOMMENDATIONS:END -->"
    child_section = child_start + "\n" + recommendations_table(children) + child_end
    if START in readme or END in readme:
        if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(START) > readme.index(END):
            raise ValueError("README has invalid inventory markers")
        readme = readme[:readme.index(START)] + section + readme[readme.index(END) + len(END):]
    else:
        readme = readme.rstrip() + "\n\n" + section + "\n"
    if child_start in readme or child_end in readme:
        if readme.count(child_start) != 1 or readme.count(child_end) != 1 or readme.index(child_start) > readme.index(child_end):
            raise ValueError("README has invalid recommendation markers")
        readme = readme[:readme.index(child_start)] + child_section + readme[readme.index(child_end) + len(child_end):]
    else:
        readme = readme.rstrip() + "\n\n" + child_section + "\n"
    readme = with_video_section(readme, root)
    experiments_readme = "# proposeTHAT experiments\n\nThis full index is generated from the actual folders and records. Do not edit manually.\n\n" + table(entries, "../")
    return {readme_path: readme, root / "experiments" / "README.md": experiments_readme,
            root / "inventory" / "experiments.json": payload,
            root / "inventory" / "recommendations.json": recommendations_payload(children)}

def main():
    parser = argparse.ArgumentParser()
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--write", action="store_true")
    actions.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        expected = generate()
    except (OSError, ValueError) as e:
        parser.exit(2, "FAIL: " + str(e) + "\n")
    stale = [p for p, data in expected.items() if not p.is_file() or p.read_text() != data]
    if args.check:
        if stale:
            parser.exit(2, "FAIL: stale inventory: " + ", ".join(str(p.relative_to(ROOT)) for p in stale) + "\n")
        print("PASS: living README and JSON index match all experiment folders")
        return
    for path, data in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data)
    print("UPDATED: " + str(len(scan())) + " experiments and their child recommendations indexed")

if __name__ == "__main__":
    main()
