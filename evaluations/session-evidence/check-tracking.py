"""Exercise the installed collector in isolated projects with public synthetic exports."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HERE = Path(__file__).resolve().parent
COLLECTOR = HERE.parents[1] / "skills/skill-debug/scripts/debug.py"
SESSION = "fixture-session-a"


class Tracking(unittest.TestCase):
    def setUp(self):
        project = tempfile.TemporaryDirectory()
        self.addCleanup(project.cleanup)
        self.root = Path(project.name)
        self.source = self.root / "history.jsonl"
        self.log = self.root / ".local/debug/queue-preview" / SESSION / "events.json"

    def call(self, *args):
        result = subprocess.run(
            [sys.executable, COLLECTOR, *map(str, args)], cwd=self.root,
            capture_output=True, text=True, check=True,
        )
        return json.loads(result.stdout)

    def snapshot(self, number):
        fixture = next((HERE / "fixtures").glob(f"{number:02d}-*.jsonl"))
        self.source.write_bytes(fixture.read_bytes())

    def enable(self, level, start):
        self.call("set", level, "--source", self.source, "--session", SESSION, "--start", start)
        self.assertEqual(self.call("status")["level"], level)

    def record(self, start, stop, skill="intent-frame", phase="checkpoint", *options):
        return self.call(
            "record", skill, "--session", SESSION, "--work", "queue-preview",
            "--run", skill + "-1", "--phase", phase, "--start", start, "--stop", stop,
            "--note", "Confirm the inclusive deadline", *options,
        )

    def events(self):
        return json.loads(self.log.read_text())

    def test_control_boundaries_and_replay(self):
        self.snapshot(1)
        self.assertEqual(self.call("status")["level"], "off")
        self.record(1, 3)
        self.assertFalse(self.log.exists())
        self.enable("full", 3)
        self.assertEqual(self.call("bounds", "--session", SESSION)["stop"], 12)
        self.record(3, 12, phase="start")
        self.snapshot(2)
        self.record(3, 17)
        self.snapshot(3)
        self.record(3, 19, phase="finish")
        self.call("set", "off")
        self.record(19, 24)
        self.snapshot(4)
        self.enable("full", 24)
        self.record(24, 29, "plan-change", "start", "--shared")
        self.snapshot(5)
        self.enable("cost", 29)
        self.record(29, 35, "implement-change", "start")
        self.snapshot(6)
        self.record(33, 37, "implement-change", "finish")
        events = self.events()
        self.assertEqual([e["skill"] for e in events],
                         ["intent-frame", "intent-frame", "intent-frame", "plan-change",
                          "implement-change", "implement-change"])
        self.assertTrue(events[3]["shared"])
        rows = [r for event in events for r in event["records"]]
        self.assertEqual([r["ordinal"] for r in rows],
                         [3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 24, 25, 26, 27, 33, 34, 35])
        self.assertEqual(rows[2]["input"], "Read the adopted profile and selected source.")
        self.assertEqual(rows[3]["counts"]["total_tokens"], 24)
        self.assertIsNone(rows[-2]["counts"])
        self.assertTrue(events[-2]["gaps"])
        self.assertNotIn("note", events[-1])
        self.assertNotIn("stats-only", self.log.read_text())
        self.assertNotIn("fresh-context-task", self.log.read_text())

    def test_late_counts_and_conflicts(self):
        self.snapshot(5)
        self.enable("cost", 34)
        self.record(34, 35)
        usage = json.loads(self.source.read_text().splitlines()[-1])
        usage["counts"] = {"input_tokens": 6, "cached_input_tokens": 4, "output_tokens": 2}
        with self.source.open("a") as output:
            for index in (35, 36, 37):
                usage["ordinal"] = index
                if index == 37:
                    usage["counts"]["output_tokens"] = 5
                output.write(json.dumps(usage) + "\n")
        self.record(34, 38)
        missing, recovered = self.events()
        self.assertIsNone(missing["records"][0]["counts"])
        self.assertEqual(len(recovered["records"]), 1)
        self.assertEqual(recovered["records"][0]["counts"]["total_tokens"], 8)
        self.assertIn("Conflicting usage at ordinal 37", recovered["gaps"])

    def test_invalid_window_and_settings(self):
        self.snapshot(4)
        self.enable("full", 24)
        with self.assertRaises(subprocess.CalledProcessError):
            self.record(19, 29)
        with self.assertRaises(subprocess.CalledProcessError):
            self.call("bounds", "--session", "other-session")
        (self.root / ".local/skill-debug.json").write_text('{"level":"unknown"}')
        with self.assertRaises(subprocess.CalledProcessError):
            self.record(24, 29)
        self.assertFalse(self.log.exists())

    def test_git_local_exclusion(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.call("prepare")
        self.snapshot(1)
        self.enable("steps", 3)
        self.record(3, 7)
        ignored = subprocess.run(
            ["git", "check-ignore", ".local/skill-debug.json", str(self.log)],
            cwd=self.root, capture_output=True, text=True, check=True,
        )
        self.assertEqual(len(ignored.stdout.splitlines()), 2)
        subprocess.run(["git", "add", "-f", ".local/skill-debug.json"], cwd=self.root, check=True)
        with self.assertRaises(subprocess.CalledProcessError):
            self.call("set", "full")
        self.assertEqual(self.call("status")["level"], "steps")

    def test_reject_linked_directory(self):
        self.call("set", "steps")
        other = self.root / "other"
        other.mkdir()
        (self.root / ".local/debug").symlink_to(other)
        with self.assertRaises(subprocess.CalledProcessError):
            self.call("record", "plan-change", "--session", SESSION, "--run", "plan-1",
                      "--phase", "start")
        self.assertEqual(list(other.iterdir()), [])

    def test_steps_and_missing_export(self):
        self.snapshot(2)
        self.enable("steps", 13)
        self.record(13, 17)
        self.source.unlink()
        self.record(17, 18)
        first, second = self.events()
        self.assertEqual(first["note"], "Confirm the inclusive deadline")
        self.assertEqual([r["type"] for r in first["records"]], ["usage"])
        self.assertTrue(second["gaps"])
        self.assertEqual(second["records"], [])

    def test_session_only_without_export(self):
        self.call("set", "cost")
        result = self.call("record", "skill-debug", "--session", SESSION, "--run", "setup",
                           "--phase", "start")
        self.assertTrue(result["gaps"])
        log = self.root / ".local/debug/sessions" / SESSION / "events.json"
        self.assertEqual(json.loads(log.read_text())[0]["records"], [])


if __name__ == "__main__":
    unittest.main()
