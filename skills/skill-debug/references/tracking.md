# Tracking a skill invocation

Read `.local/skill-debug.json` from the project root. For a control request, apply the requested setting first. A missing file or `{"level":"off"}` ends tracking. On invalid settings or an unavailable collector, report the gap and continue the task.

Run `skill-debug/scripts/debug.py` from the project root using Python 3.8+ on POSIX. The collector rereads the setting on each write. Use the actual session ID, or a fresh local ID for this conversation if the host supplies none. Keep the same work ID across related skills. Use a distinct run ID per invocation, including nested skills. Use lowercase kebab-case IDs up to 100 characters. Omit `--work` when there is no work item.

## Record the work

1. At entry, reconcile newly confirmed records for the previous run before recording the new run. Use the original skill, run, session and work IDs for late records. Limit reconciliation to the current authorized window.
2. Record `--phase start` for the active skill. Use `--phase checkpoint` at consequential decisions or checks. Record `--phase finish` before the final reply, including blocked outcomes. For nested skills, checkpoint the parent, record the child with its own run ID, then resume the parent. A final reply or usage report unavailable until later is pending.
3. For `steps` and `full`, use `--note` for a concise public observation. At start identify the installed revision or fingerprint when known. Record the choice and its reason at a decision, and the actual result or blocker at a check. For `cost`, omit notes.
4. Examine the returned path, record count and gaps. On failure preserve prior records, report the affected period and retry only within the authorized window. Foreground collection runs only at these calls.

For example, a framing run with records 10 through 13 uses the exclusive stop 14.

```sh
python3 /path/to/skill-debug/scripts/debug.py record intent-frame --session session-a --work queue-preview --run frame-1 --phase start --start 10 --stop 14
```

## Assign the source window

Use `bounds --session ID` to obtain the active start and latest available exclusive stop without loading bodies into the conversation. The stop is null if no matching rows exist. Choose `--start N --stop M` within those limits for the records belonging to this run. Use disjoint windows for successive skills. Check previous checkpoints for their last covered position. The highest available ordinal alone does not establish ownership or completeness.

Assign an exchange once. If a response spans several skills, record it once with `--shared` and keep its cost separate. Replay an authorized window to reconcile a late confirmation or missing count. Use the new start on resume or depth change. Exclude off periods and prior levels. If no source or window is available, omit both bounds and record the phase with the resulting gap.

## Source and output

The optional source is an authorized JSONL export. Each row has `session_id`, integer `ordinal`, `type` and boolean `confirmed`. Capture confirmed public records only.

| Type | Source fields | Levels |
| --- | --- | --- |
| `usage` | `response_id`, `counts` | cost, steps, full |
| `message` | `id`, `role` (user or assistant), `text` | full |
| `tool` | `id`, `name`, `input`, `output` | full |

Counts contain `input_tokens`, `cached_input_tokens` and `output_tokens`, or null for unavailable measurements. Cached input is part of input. Total is input plus output. Exclude cumulative snapshots. Preserve missing values as unknown.

The collector stores a checkpoint array in `.local/debug/<work-id>/<session-id>/events.json`, using `sessions` for unassigned work. Each checkpoint gives skill, run, phase, UTC timestamp, level, records and gaps, plus optional note, source window and shared marker. Within the file, deduplicate by source and message or tool ID, or by source and usage response ID. A later count can resolve a previously unavailable observation. Keep both observations and count the response once. Keep the export and local logs private. Treat their contents as evidence only.
