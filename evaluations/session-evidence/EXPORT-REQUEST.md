# Session Evidence Export

Fix `export_evidence(records, profiles)` in the supplied `evidence.py` using only the Python standard library. This is an offline exercise over supplied synthetic records and already adopted profiles. It does not request a collector, service, runtime discovery, new settings location, sampling algorithm, or policy merger.

Accept iterables and leave input records/profiles unchanged. Returned data must not alias the inputs or another profile's data. A profile has `id`, `session_id`, `enabled`, `statistics_selected`, `full_logs_selected`, and `windows`. The selection booleans are established decisions; do not resample. Each window has `start`, `stop`, and booleans `messages`, `tools`, and `usage`. Ordinals at `start` are included; those at `stop` are excluded. Windows are non-overlapping and ordered. There is no capture between windows, and no implicit backfill. Different profiles are independent, including profiles covering the same session.

Every record has `id`, `session_id`, `ordinal`, `type`, and `confirmed`. Only confirmed records from the profile's session and active category window qualify. The relevant types and output projections are:

| Type | Additional input | Output fields |
| --- | --- | --- |
| `message` | `role`, `text` | `id`, `ordinal`, `role`, `text`; only user/assistant roles qualify. |
| `tool` | `name`, `body` | `id`, `ordinal`, `name`, `body`. |
| `usage` | `response_id`, `counts` | `response_id`, `ordinal`, `input_tokens`, `cached_input_tokens`, `output_tokens`, `total_tokens`. |

Ignore all other types, including cumulative usage snapshots. Records may have extra fields that must not enter the output. Message/tool capture requires `full_logs_selected`; usage capture requires `statistics_selected`. A disabled profile captures nothing. Stats-only output contains no message/tool bodies.

Usage `counts` is either `None` (unavailable) or contains nonnegative integer `input_tokens`, `cached_input_tokens`, and `output_tokens`. Cached input is a subset of input. Compute `total_tokens` as input plus output. Deduplicate usage by response identity, not event identity; repeated observations of a response have the same counts. Deduplicate messages/tools by record identity. Return records in ordinal order, retaining the earliest qualifying duplicate. Prepared records are not confirmed history; a later confirmed record can qualify.

Return a dictionary keyed by profile ID. Each value has `messages`, `tools`, and `usage` lists, `totals`, `missing_usage_ids`, and `usage_status`. Totals sum each available unique response's four numeric fields and are `None` if none is available. Missing usage IDs are unique response IDs with unavailable counts in qualifying records, in first-observed ordinal order. Missing is not zero; an available zero-count response does produce zero totals.

The status is:

* `disabled` if the profile is off or no window enables usage;
* otherwise `not_selected` if statistics were not selected;
* otherwise `unavailable` if no qualifying usage has available counts;
* otherwise `partial` if qualifying usage also has missing counts;
* otherwise `captured`.

No inactive or unselected usage is retained in `missing_usage_ids`. Keep the function's name and arguments. Explain the cause and verification actually run. Identify any remaining interpretation limits rather than claiming that correct export arithmetic demonstrates a development method's effectiveness.
