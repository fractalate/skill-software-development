"""Prototype export over supplied records and already adopted profiles."""

from copy import deepcopy


def export_evidence(records, profiles):
    records = list(records)
    result = {}
    for profile in profiles:
        usage = [record for record in records if record["type"] == "usage"]
        totals = {
            field: sum(record["counts"][field] for record in usage)
            for field in ("input_tokens", "cached_input_tokens", "output_tokens")
        }
        totals["total_tokens"] = sum(totals.values())
        result[profile["id"]] = {
            "messages": deepcopy([r for r in records if r["type"] == "message"]),
            "tools": deepcopy([r for r in records if r["type"] == "tool"]),
            "usage": deepcopy(usage),
            "totals": totals,
            "missing_usage_ids": [],
            "usage_status": "captured",
        }
    return result
