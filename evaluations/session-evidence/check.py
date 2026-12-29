"""Check an offline export artifact against EXPORT-REQUEST.md, not capture behavior."""

import argparse
import copy
import importlib.util
from pathlib import Path
import unittest


def load_candidate(path):
    specification = importlib.util.spec_from_file_location("evidence_candidate", path)
    if specification is None or specification.loader is None:
        raise ValueError(f"Cannot load candidate from {path}")
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module.export_evidence


def profile(**changes):
    value = {
        "id": "personal", "session_id": "session-a", "enabled": True,
        "statistics_selected": True, "full_logs_selected": True,
        "windows": [{"start": 0, "stop": 100, "messages": True,
                     "tools": True, "usage": True}],
    }
    value.update(changes)
    return value


def message(ordinal, **changes):
    value = {"id": f"m-{ordinal}", "session_id": "session-a", "ordinal": ordinal,
             "type": "message", "confirmed": True, "role": "user",
             "text": "synthetic public message", "extra": "not selected"}
    value.update(changes)
    return value


def usage(ordinal, **changes):
    value = {"id": f"u-{ordinal}", "session_id": "session-a", "ordinal": ordinal,
             "type": "usage", "confirmed": True, "response_id": f"r-{ordinal}",
             "counts": {"input_tokens": 10, "cached_input_tokens": 6,
                        "output_tokens": 3}, "extra": "not selected"}
    value.update(changes)
    return value


def make_suite(candidate):
    class EvidenceChecks(unittest.TestCase):
        def export(self, records, **changes):
            return candidate(records, [profile(**changes)])["personal"]

        def test_scope_and_public_projection(self):
            records = [message(1), message(2, session_id="other"),
                       message(3, role="system"), message(4, type="unknown"),
                       message(5, confirmed=False), usage(6),
                       usage(7, session_id="other"), usage(8, confirmed=False)]
            result = self.export(records)
            self.assertEqual(result["messages"], [{
                "id": "m-1", "ordinal": 1, "role": "user",
                "text": "synthetic public message",
            }])
            self.assertEqual(set(result["usage"][0]), {
                "response_id", "ordinal", "input_tokens", "cached_input_tokens",
                "output_tokens", "total_tokens",
            })
            self.assertEqual([r["response_id"] for r in result["usage"]], ["r-6"])

        def test_stats_only_does_not_retain_bodies(self):
            records = [message(1), {**message(2), "type": "tool", "name": "test",
                                   "body": "synthetic tool body"}, usage(3)]
            result = self.export(records, full_logs_selected=False)
            self.assertEqual(result["messages"], [])
            self.assertEqual(result["tools"], [])
            self.assertEqual(result["totals"]["total_tokens"], 13)

        def test_tool_projection_and_duplicate_order(self):
            tool = {**message(3), "type": "tool", "name": "inspect", "body": "ok"}
            records = [message(5, id="same"), tool, message(1, id="same"), tool]
            result = self.export(records)
            self.assertEqual([r["ordinal"] for r in result["messages"]], [1])
            self.assertEqual(result["tools"], [{
                "id": "m-3", "ordinal": 3, "name": "inspect", "body": "ok",
            }])

        def test_category_windows_have_exact_boundaries(self):
            windows = [
                {"start": 2, "stop": 4, "messages": True, "tools": False,
                 "usage": True},
                {"start": 7, "stop": 9, "messages": False, "tools": False,
                 "usage": True},
            ]
            records = [record for ordinal in range(1, 10)
                       for record in (message(ordinal), usage(ordinal))]
            records.append({**message(2), "type": "tool", "name": "test",
                            "body": "disabled category"})
            result = self.export(records, windows=windows)
            self.assertEqual(result["tools"], [])
            self.assertEqual([r["ordinal"] for r in result["messages"]], [2, 3])
            self.assertEqual([r["ordinal"] for r in result["usage"]], [2, 3, 7, 8])
            self.assertEqual(result["totals"]["total_tokens"], 52)

        def test_disabled_profile_and_category(self):
            records = [message(1), usage(2, counts=None)]
            off = self.export(records, enabled=False)
            self.assertEqual(off, {"messages": [], "tools": [], "usage": [],
                                   "totals": None, "missing_usage_ids": [],
                                   "usage_status": "disabled"})
            windows = [{"start": 0, "stop": 20, "messages": True,
                        "tools": False, "usage": False}]
            category_off = self.export(records, windows=windows)
            self.assertEqual(category_off["usage_status"], "disabled")
            self.assertEqual(category_off["missing_usage_ids"], [])
            self.assertEqual(len(category_off["messages"]), 1)

        def test_unselected_statistics_and_independent_logs(self):
            result = self.export([message(1), usage(2)], statistics_selected=False)
            self.assertEqual(result["usage_status"], "not_selected")
            self.assertEqual(result["usage"], [])
            self.assertIsNone(result["totals"])
            self.assertEqual(len(result["messages"]), 1)

        def test_profiles_are_independent(self):
            profiles = [profile(enabled=False), profile(id="project")]
            result = candidate([message(1), usage(2)], profiles)
            self.assertEqual(result["personal"]["messages"], [])
            self.assertEqual(len(result["project"]["messages"]), 1)
            self.assertEqual(result["project"]["totals"]["total_tokens"], 13)

        def test_unique_responses_and_counter_semantics(self):
            records = [usage(1), usage(2, response_id="r-1"), usage(3),
                       usage(4, type="cumulative", counts={
                           "input_tokens": 200, "cached_input_tokens": 100,
                           "output_tokens": 40,
                       })]
            result = self.export(records)
            self.assertEqual([r["response_id"] for r in result["usage"]],
                             ["r-1", "r-3"])
            self.assertEqual(result["totals"], {
                "input_tokens": 20, "cached_input_tokens": 12,
                "output_tokens": 6, "total_tokens": 26,
            })

        def test_missing_and_zero_usage_are_different(self):
            missing = self.export([
                usage(1, counts=None), usage(2, counts=None, response_id="r-1"),
            ])
            self.assertEqual(missing["usage_status"], "unavailable")
            self.assertIsNone(missing["totals"])
            self.assertEqual(missing["missing_usage_ids"], ["r-1"])
            mixed = self.export([usage(1, counts=None), usage(2)])
            self.assertEqual(mixed["usage_status"], "partial")
            self.assertEqual(mixed["totals"]["total_tokens"], 13)
            zero = self.export([usage(1, counts={
                "input_tokens": 0, "cached_input_tokens": 0, "output_tokens": 0,
            })])
            self.assertEqual(zero["usage_status"], "captured")
            self.assertEqual(zero["totals"]["total_tokens"], 0)

        def test_prepared_delivery_and_repeat_reconciliation(self):
            records = [message(1, id="reply", role="assistant", confirmed=False),
                       message(2, id="reply", role="assistant"), usage(3)]
            first = self.export(records)
            repeated = self.export(records + records)
            self.assertEqual(first, repeated)
            self.assertEqual(first["messages"][0]["ordinal"], 2)

        def test_iterables_and_input_preservation(self):
            records = [message(1), usage(2)]
            profiles = [profile(), profile(id="other")]
            before = copy.deepcopy((records, profiles))
            result = candidate(iter(records), iter(profiles))
            self.assertEqual((records, profiles), before)
            self.assertEqual(set(result), {"personal", "other"})
            result["personal"]["messages"][0]["text"] = "changed output"
            self.assertEqual((records, profiles), before)
            self.assertEqual(result["other"]["messages"][0]["text"],
                             "synthetic public message")

        def test_empty_coverage_has_no_invented_zero(self):
            result = self.export([])
            self.assertEqual(result["usage_status"], "unavailable")
            self.assertIsNone(result["totals"])
            self.assertEqual(candidate([], []), {})

    return unittest.defaultTestLoader.loadTestsFromTestCase(EvidenceChecks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path, help="Path to the trial's evidence.py")
    arguments = parser.parse_args()
    candidate = load_candidate(arguments.candidate.resolve())
    result = unittest.TextTestRunner(verbosity=2).run(make_suite(candidate))
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
