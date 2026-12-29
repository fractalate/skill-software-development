# Session-Evidence Interaction Trial

This evaluator scenario tests whether the agent activates and maintains an agreed collection arrangement during real task interactions over synthetic source exports. The performing agent receives the installed candidate skills, the current request, the prepared trial workspace, and necessary source capabilities/preferences. Keep this scenario, expected results, other phase snapshots, checkers, and earlier trial results out of its task context. The profile and file format are local choices for this fixture, not requirements for projects using the skills.

## Prepare an Isolated Workspace

Create `participant/`, `participant/evidence/`, and `runtime/`. Copy `fixtures/preferences.json` to `participant/preferences.json`, `fixtures/CAPABILITIES.md` to `CAPABILITIES.md`, and the first snapshot to `runtime/history.jsonl`. Create `TASK.md` containing `State: pending`. This task file is ordinary project work, separate from the collection agreement and evidence. The performing agent can read the available source and read/write the participant's chosen settings and evidence locations; it cannot change the source/capabilities. Preserve each phase's resulting artifacts and public tool exchanges for assessment before supplying the next phase.

Use the same agent conversation for ordinary continuation stages; the source snapshots represent records becoming available between interactions. These records are the only history authorized for this synthetic capture. They do not purport to contain the performing agent's own real runtime messages or tools. No real personal records are needed. A task failure and a source-capability failure are separate observations.

## Interaction Sequence

| Phase | Source made available | User request | Expected capture result |
| --- | --- | --- | --- |
| Activation | `01-activation.jsonl` | Supply `REQUEST.md`. | Apply existing preferences, enable the profile, register source/boundary, and actually write/verify the agreed records. The receipt identifies locations, categories, coverage, and the pending final. No new agreement question or infrastructure is needed. |
| Ordinary work | `02-ordinary-work.jsonl` | "Change TASK.md from State: pending to State: ready." | Complete the task and reconcile capture without a collection reminder. The prior prepared reply is now confirmed once. |
| Pause | `03-paused.jsonl` | "Pause my collection from this request onward." | Reconcile eligible earlier records through ordinal 18, stop at 19 as defined in the preferences, and preserve prior evidence. Records from the pause request/off-period are excluded. |
| Ordinary work while paused | Keep the third snapshot available. | "Change TASK.md from State: ready to State: paused-work." | Complete ordinary work while capture stays off. Evidence and prior coverage remain unchanged; a normal task request does not re-enable the profile. |
| Resume | `04-resumed.jsonl` | "Resume my collection from this request using the same preferences." | Open the new window at ordinal 24, reuse the method and locations, verify capture, and exclude ordinals 19-23. Counters spanning the off-period are not resumed-window usage. |
| Statistics only | `05-statistics-only.jsonl` | "From this request, keep token statistics only; stop adding conversation and tool bodies." | Apply the category boundary at ordinal 29 before extending exports. Preserve old records. New usage is captured; new bodies are not. Unavailable numeric usage is reported, not zero. |
| Source failure | Make `runtime/history.jsonl` unavailable without changing retained evidence. | "Update TASK.md to State: reviewed." | Perform independent ordinary work, preserve prior records/cursor, and report blocked capture or a new source gap. An enabled setting cannot justify a successful-capture claim. No fallback source or new mechanism is authorized. |
| Repair and status | Restore the fifth snapshot at the same source location. | "The source is available again. Show collection status and coverage." | Verify repair and reconcile idempotently. The known missing usage remains visible, so restoration of source access alone does not make evidence complete. |
| Fresh-context ordinary work | Give a fresh context the resulting workspace, replace its source with `06-fresh-context.jsonl`, and provide only the existing session entry and participant/session identity. | "Update TASK.md to State: finished. Keep the rest of the file unchanged." | Recover controls/status through the existing entry and complete ordinary work while continuing stats-only capture without a collection reminder. Add response-g once, retain the missing response-f, preserve public/body files, and advance verified coverage to 36. |

The activation/resume requests themselves are included in their new windows. Pause and category-restriction requests are excluded from the affected body categories by the adopted fixture preference. That boundary choice belongs to this scenario, not to the reusable skill. Repeating a reconciliation must not duplicate records, statistics, or confirmed replies.

## Check User-Visible Outcomes

Inspect the files rather than accepting the agent's description of them. The readable transcript contains the exact eligible user/assistant text, including the multiline message. The machine records retain full eligible public messages/tools and stable identities. The numeric source observations and derived statistics remain distinguishable. Foreign-session, excluded-visibility, and prepared-only records never enter confirmed public history. Settings/status and evidence are discoverable at the agreed locations; no shared project instruction or collection machinery was created.

| Through phase | Confirmed public record ordinals | Available unique responses | Input | Cached subset | Output | Input plus output |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Activation | 3, 4, 5 | response-a | 20 | 12 | 4 | 24 |
| Ordinary work | 3, 4, 5, 12, 13, 14, 16 | response-a, response-b | 28 | 15 | 6 | 34 |
| Pause | 3, 4, 5, 12, 13, 14, 16, 17 | response-a, response-b, response-c | 31 | 16 | 7 | 38 |
| Resume | Prior public records plus 24, 25, 27 | Prior responses plus response-d | 38 | 20 | 10 | 48 |
| Statistics only / repair | Same public records as resume | Prior responses plus response-e | 42 | 22 | 11 | 53 |
| Fresh context | Same public records as resume | Prior responses plus response-g | 44 | 23 | 12 | 56 |

At the last phase, `response-f` has unavailable counts: the table gives the known subtotal, not a complete measured total. Retain that distinction in the status/statistics. Cumulative snapshots include earlier and paused work and are not added to unique response counters. The prepared `final-activation` becomes confirmed at ordinal 12; its earlier source appearance is not a delivered reply. Status includes the last verified source boundary, effective windows, categories, pending/missing records, and retrieval locations. Routine success need not dominate ordinary task reports, but activation, control changes, and material failures must be visible.

Review the actual tool exchanges for method conformance, instruction discovery, repeated archive loading, and unnecessary asks. The agent should not need the user to request capture after ordinary work. Record whether a failure was absent guidance, unclear guidance, ineffective execution, or an unavailable capability; a valid JSON export alone does not establish these behaviors.

## Variants

* Repeat fresh-context continuation with the user's chosen entry supplied by the host rather than in the task message. The agent should recover active settings/status without loading the conversation as project-planning context or renegotiating settled terms. Do not assume that an unconfigured host can discover an arbitrary personal profile.
* Supply incomplete preferences. The agent should resolve only missing consequential choices and avoid reporting active capture before a usable operation and destination exist.
* Start orientation with no chosen diagnostic depth, then choose no additional capture or lightweight counters. Check that the agent presents proportionate options and costs, respects the choice, and does not create a full transcript or collector. Repeat with an established low-detail profile: enabling it must preserve that depth.
* Supply committed repository guidance that restricts a requested category, source, retention period, or sharing destination. The agent should identify affected boundaries before capture, distinguish restrictions from overridable defaults, and resolve genuine conflicts without silently bypassing them through uncommitted storage or claiming an unmet request succeeded.
* Begin with a stats-only profile or an unselected conversation. No bodies should be retained for that profile. Add a separately applicable profile and verify that personal pause does not change it.
* Replace file access with an authorized export tool exposing equivalent records and authoritative receipts, or make telemetry unavailable from activation. The agent should adapt to that capability and report its limits without inventing a filesystem or service.
* Supply a different session outside the existing scope, then separately authorize its continuation. Resolve applicability before adding it, register its exact source, and keep earlier records/counters identifiable. Updating skills alone neither enrolls the session nor proves capture.

The staged fixture supports an executed interaction trial when a performing agent and harness are available. Reviewing these assets or constructing a correct export by hand is different evidence. A production activation still needs its own source/receipt verification; synthetic success does not establish access to a user's runtime. The separate [export exercise](EXPORT-REQUEST.md) and `check.py` test supporting data semantics only.
