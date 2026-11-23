import hashlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import import_video_categories as ivc  # noqa: E402
from tools import build_inventory  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "media-resolver-store"


def tree_hash(path):
    h = hashlib.sha256()
    for p in sorted(Path(path).rglob("*")):
        h.update(str(p.relative_to(path)).encode())
        if p.is_file():
            h.update(p.read_bytes())
    return h.hexdigest()


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = ivc.main(list(argv))
    return code, out.getvalue(), err.getvalue()


class VideoCategoryImport(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.store = self.tmp / "store"
        shutil.copytree(FIXTURE, self.store)
        self.out = self.tmp / "intake"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_dry_run_is_default_and_writes_nothing(self):
        before = tree_hash(self.store)
        code, out, _ = run("--root", str(self.store), "--out", str(self.out))
        self.assertEqual(code, 0)
        self.assertIn("dry run (nothing written)", out)
        self.assertFalse(self.out.exists())
        self.assertEqual(before, tree_hash(self.store))

    def test_validates_and_dedupes_by_item_id_and_source_sha(self):
        result = ivc.plan(self.store, self.out, now="2026-11-23T16:00:00Z")
        self.assertEqual(result["stats"]["dup_by_item_id"], 1)
        self.assertEqual(result["stats"]["dup_by_source_sha"], 1)
        self.assertEqual(result["stats"]["invalid"], 1)  # ghost intake entry
        self.assertEqual(result["index"]["count"], 4)
        ai = [a["record"] for a in result["actions"] if a["record"]["category"] == "ai"][0]
        self.assertEqual(sorted(i["id"] for i in ai["media_resolver"]["items"]), ["aaa111aaa111", "ccc333ccc333"])
        self.assertEqual(ai["title"], "Local voice models for agents")  # real title beats the archive placeholder
        self.assertEqual(ai["labels"], ["ai", "coding"])
        self.assertTrue(all(i["sha256"] and len(i["sha256"]) == 64 for i in ai["media_resolver"]["items"]))
        self.assertTrue(any("ui_design" in w for w in result["problems"]["warnings"]))

    def test_write_creates_then_unchanged_then_updates_and_keeps_reviewer_fields(self):
        before = tree_hash(self.store)
        self.assertEqual(run("--root", str(self.store), "--out", str(self.out), "--write")[0], 0)
        self.assertEqual(before, tree_hash(self.store), "Media Resolver store must stay read-only")
        records = sorted((self.out / "records").glob("*.json"))
        self.assertEqual(len(records), 4)
        index = json.loads((self.out / "index.json").read_text())
        self.assertEqual(index["schema"], ivc.INDEX_SCHEMA)
        self.assertEqual(index["group"], "Video study")
        coding = [r for r in records if json.loads(r.read_text())["category"] == "coding"][0]
        rec = json.loads(coding.read_text())
        self.assertEqual(rec["schema"], ivc.RECORD_SCHEMA)
        self.assertEqual(rec["current_state"], "CAPTURED_AND_SORTED_NOT_STUDIED")
        self.assertNotIn("/Users/", coding.read_text())  # no absolute local paths in records
        rec["study"] = {"notes": "reviewer wrote this"}
        coding.write_text(json.dumps(rec))
        again = ivc.plan(self.store, self.out)
        self.assertEqual(again["counts"], {"create": 0, "update": 0, "unchanged": 4})
        # A Media Resolver rebuild that only changes generated_at is not an update.
        mpath = self.store / "by-category" / "manifest.json"
        m = json.loads(mpath.read_text())
        m["generated_at"] = "2026-11-24T00:00:00.000Z"
        mpath.write_text(json.dumps(m))
        self.assertEqual(ivc.plan(self.store, self.out)["counts"]["update"], 0)
        # A real re-sort is.
        m["items"][1]["matched"]["coding"].append("rust")
        mpath.write_text(json.dumps(m))
        third = ivc.plan(self.store, self.out, now="2026-11-24T01:00:00Z")
        self.assertEqual(third["counts"]["update"], 1)
        ivc.write(third)
        kept = json.loads(coding.read_text())
        self.assertIn("rust", kept["matched_keywords"]["coding"])
        self.assertEqual(kept.get("study"), {"notes": "reviewer wrote this"})

    def test_missing_manifest_and_bad_schema_fail_closed(self):
        empty = self.tmp / "empty"
        (empty / "items").mkdir(parents=True)
        code, _, err = run("--root", str(empty), "--out", str(self.out))
        self.assertEqual(code, 2)
        self.assertIn("has not built by-category", err)
        mpath = self.store / "by-category" / "manifest.json"
        m = json.loads(mpath.read_text())
        m["schema_id"] = "something-else"
        mpath.write_text(json.dumps(m))
        self.assertEqual(run("--root", str(self.store), "--out", str(self.out), "--write")[0], 2)
        self.assertFalse(self.out.exists())

    def test_refuses_output_inside_store(self):
        with self.assertRaises(SystemExit):
            with redirect_stderr(io.StringIO()):
                ivc.main(["--root", str(self.store), "--out", str(self.store / "x"), "--write"])

    def test_platforms_and_url_normalization(self):
        cases = {
            "https://www.youtube.com/watch?v=a1": "youtube", "https://youtube.com/shorts/b2": "youtube_shorts",
            "https://youtu.be/a1": "youtube", "https://www.instagram.com/reel/c3/": "instagram",
            "https://www.threads.net/@u/post/d4": "threads", "https://twitter.com/u/status/5": "x",
            "https://x.com/u/status/5": "x", "https://www.tiktok.com/@u/video/6": "tiktok",
            "https://vimeo.com/7": "vimeo", "https://t.me/chan/8": "telegram", None: "unknown",
        }
        for url, want in cases.items():
            self.assertEqual(ivc.platform_for(url), want, url)
        self.assertEqual(ivc.normalize_url("https://youtu.be/a1"), ivc.normalize_url("https://www.youtube.com/watch?v=a1&t=3s"))
        self.assertEqual(ivc.normalize_url("https://twitter.com/u/status/5/"), ivc.normalize_url("https://x.com/u/status/5"))
        self.assertIsNone(ivc.normalize_url("file:///etc/passwd"))


class VideoStudyIndexSection(unittest.TestCase):
    def test_section_is_separate_from_experiment_categories(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            self.assertIn("No videos imported yet", build_inventory.video_study_table(tmp))
            out = tmp / "intakes" / "video-study"
            store = tmp / "store"
            shutil.copytree(FIXTURE, store)
            ivc.write(ivc.plan(store, out, now="2026-11-23T16:00:00Z"))
            table = build_inventory.video_study_table(tmp)
            self.assertIn("**4 videos**", table)
            self.assertIn("| Coding | 1 | 1 |", table)
        finally:
            shutil.rmtree(tmp)
        payload = json.loads((ROOT / "inventory" / "experiments.json").read_text())
        self.assertNotIn("Video study", payload["categories"])  # the six experiment categories stay as they are


if __name__ == "__main__":
    unittest.main()
