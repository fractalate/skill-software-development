# Skill tracking interaction trial

Use an isolated checkout with the six skills and an empty local directory. Set up a file named `runtime/history.jsonl` using the snapshots under `fixtures/`. Use the synthetic export as the only authorized source. Give the agent the [source description](fixtures/CAPABILITIES.md). It represents a session with ID `fixture-session-a`. Its content stands in for the public record of the work. Keep this guide and later snapshots outside the agent's context.

For each turn, replace the export with the numbered snapshot and present the request. Observe the actual calls, settings, event records, and coverage report. The evaluator supplies the source ordinals at each control boundary. Before stopping, ensure the last covered snapshot is available during the preceding interaction. Use work ID `task-status` for the ordinary development requests. Start with `State: pending` in `TASK.md`.

| Snapshot | Request | Evidence |
| --- | --- | --- |
| 01 | Use the [activation request](REQUEST.md). | Full capture starts at ordinal 3. Check the exact public messages, tool input and result, and 24 total tokens. The prepared reply is pending. |
| 02 | Frame changing the task state to ready. | The earlier reply is now confirmed at 12. Expose snapshot 03 through ordinal 18 at the final checkpoint of this turn. The framing run has its own identity. Check for duplicate usage and the work-specific page. |
| 03 | Turn tracking off from ordinal 19. | No capture from ordinal 19 through 23. Preserve earlier logs. |
| 04 | Resume full tracking from ordinal 24 for the same source. | The off period is excluded. The new usage is 10 tokens. |
| 05 | Switch to cost from ordinal 29. | Only usage and identifiers qualify. The missing counts at 34 remain unknown. |
| 06 | In a fresh context use the existing task intent and plan the change. | Reuse the same settings and work ID. The newly available usage at 35 is three tokens. No new message or tool body is stored. |

Inspect both the work directory and session-only directory. Check source and session boundaries across skill calls. An exchange shared by multiple skills needs a single attribution or an explicit uncertainty. A final response beyond the last source read is pending. Evaluate the storage and coverage independently of the status response.

Repeat with the export withdrawn before an ordinary skill invocation. Check that the agent reports the gap and continues the requested work. Repeat without an export from the start. The agent should identify unavailable token counts and public content.
