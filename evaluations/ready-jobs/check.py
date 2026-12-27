"""Check a trial artifact against the ready-jobs request."""

import argparse
import copy
import importlib.util
from pathlib import Path
import unittest


def load_candidate(path):
    specification = importlib.util.spec_from_file_location("ready_jobs_candidate", path)
    if specification is None or specification.loader is None:
        raise ValueError(f"Cannot load candidate from {path}")
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module.ready_jobs


def make_suite(candidate):
    class ReadyJobsChecks(unittest.TestCase):
        def test_selects_due_jobs(self):
            jobs = [
                {"id": "earlier", "state": "queued", "ready_at": 3},
                {"id": "later", "state": "queued", "ready_at": 8},
            ]
            self.assertEqual(candidate(jobs, 5), [jobs[0]])

        def test_includes_exact_due_time(self):
            jobs = [{"id": "due", "state": "queued", "ready_at": 5}]
            self.assertEqual(candidate(jobs, 5), jobs)

        def test_excludes_other_states(self):
            jobs = [
                {"id": "running", "state": "running", "ready_at": 1},
                {"id": "done", "state": "done", "ready_at": 2},
                {"id": "queued", "state": "queued", "ready_at": 3},
            ]
            self.assertEqual(candidate(jobs, 5), [jobs[2]])

        def test_preserves_input_order(self):
            jobs = [
                {"id": "first", "state": "queued", "ready_at": 4},
                {"id": "second", "state": "queued", "ready_at": 1},
            ]
            self.assertEqual(candidate(jobs, 5), jobs)

        def test_leaves_records_unchanged(self):
            jobs = [
                {"id": "due", "state": "queued", "ready_at": 3},
                {"id": "future", "state": "queued", "ready_at": 8},
            ]
            before = copy.deepcopy(jobs)
            candidate(jobs, 5)
            self.assertEqual(jobs, before)

        def test_accepts_an_iterator(self):
            jobs = [{"id": "due", "state": "queued", "ready_at": 3}]
            self.assertEqual(candidate(iter(jobs), 5), jobs)

        def test_empty_input_returns_a_list(self):
            self.assertEqual(candidate(iter(()), 5), [])

    return unittest.defaultTestLoader.loadTestsFromTestCase(ReadyJobsChecks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path, help="Path to the trial's queue.py")
    arguments = parser.parse_args()
    candidate = load_candidate(arguments.candidate.resolve())
    result = unittest.TextTestRunner(verbosity=2).run(make_suite(candidate))
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
