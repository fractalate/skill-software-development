---
name: skill-debug
description: "Turn local skill tracking on or off, change detail, or check coverage. Use for experimental token costs, skill decisions, and public session logs."
---

# Control skill tracking

Read `.local/skill-debug.json` at the project root. Missing means off. Apply the current request before collecting anything. For an active level, record the invocation at entry and exit. Use the [tracking instructions](references/tracking.md) for this invocation and subsequent skill work. Follow [local storage](references/local.md) before writing. Run the bundled `scripts/debug.py` with Python 3.8+ on POSIX from the project root.

## Select the level

| Level | Record per skill invocation |
| --- | --- |
| off | Nothing. Retain existing logs. |
| cost | Skill, run, phase, time, source coverage and native token counts. |
| steps | Cost plus short decision and verification notes. |
| full | Steps plus verbatim public conversation and tool inputs and results from the selected export. |

Use the requested level. A change in detail applies from the new boundary. Use the current authorized source and session when they still apply. For an unspecified "on", reuse a known selection or ask which level to use. Check project rules and the user's authority for the selected session. Full logging can retain sensitive tool results. Use only an explicitly authorized public source.

## Apply and verify

1. For status, run `status` and inspect the relevant session's saved checkpoints. Use `bounds --session ID` for the available source range when configured. Record the status invocation at the active level when enabled. Report the setting and observed coverage separately. For stop, run `set off` immediately and verify with `status`. Exclude the stop request and later work. Never add a finish marker after stopping.
2. To enable or change detail, run `set LEVEL --source PATH --session ID --start N` with the first authorized ordinal. Use the control request's ordinal when included. On resume or a level change start a fresh window. Preserve prior records. For a host without an export, use `set LEVEL` and identify the resulting gaps. The setting applies across this checkout. The export applies only to the named session.
3. Verify the saved setting with `status`. Record this invocation at the new level using the tracking instructions. Inspect the saved checkpoint for the requested categories, source identity, boundaries and gaps. Report the paths, effective level, covered window, observed categories, missing data and pending tail. An empty window means pending evidence. Distinguish a saved setting from verified capture. A level without an export records markers and, where selected, notes only.
4. For subsequent checkpoints use the same authorized source. If it disappears, report the gap and preserve prior observations. Reconcile only authorized windows after restoration. Leave retention and transport to the user.

## Example

From the project root, with a supplied export and explicit authorization starting at ordinal 3, use the installed script path in place of `debug.py`.

```sh
python3 debug.py set full --source runtime/history.jsonl --session fixture-session-a --start 3
python3 debug.py status
python3 debug.py bounds --session fixture-session-a
python3 debug.py record skill-debug --session fixture-session-a --run enable-1 --phase start --start 3 --stop 7
python3 debug.py record skill-debug --session fixture-session-a --run enable-1 --phase finish
python3 debug.py set off
```

Use the actual first and last observed boundaries. The final marker here has no additional confirmed source window. A later resume needs a new start ordinal.
