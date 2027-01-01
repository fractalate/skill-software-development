---
name: intent-frame
description: "Write a one-page software intention from a request, problem, or proposed feature. Use when the desired effect, scope, or meaning needs framing before a change is planned."
---

# Frame intent

Read `.local/skill-debug.json` at the project root on entry. Missing means off. For `cost`, `steps`, or `full`, follow [tracking](../skill-debug/references/tracking.md) at entry, at decisions, and on every exit, including blocked work. Suspend capture on invalid settings or a missing collector. Report the gap and continue the task.

Use [local work](../skill-debug/references/local.md) for the work ID and storage checks. For standalone use, reuse the named or uniquely matching ID, or choose an unused lowercase kebab-case ID other than `sessions`. Verify the destination is unlinked, untracked and locally excluded. If unavailable, supply the document in the conversation.

Write `.local/work/<work-id>/INTENT.md` in the project root. Read an existing page and its sibling plan before revising the intent. Preserve decisions outside the requested change.

## Identify the intention

1. Read the request, relevant project guidance, and existing descriptions of the behavior. For a change, follow one representative use through its entry point, callers, and checks. Find the difficulty that prompted the request and whose decision the page must support.
2. Identify the user's purpose, the behavior the software should provide, and the limits on this change. Distinguish a selected use case from an illustration or a deferred possibility. Preserve explicit solution choices as constraints and leave other mechanisms open. For a defect, distinguish the observed failure from the behavior that would correct it.
3. Apply Abby Covert's [*How to Make Sense of Any Mess*](https://www.howtomakesenseofanymess.com/) by comparing the words people use with the distinctions their decisions require. For example, "ready" may mean eligible to start to a scheduler and safe to retry to an operator. Trace a case where those meanings imply different actions. Name the distinction in the page.
4. Test the interpretation against a typical case and a variation that could change the result. If the answer would change the purpose or a consequential commitment, ask a focused question showing the competing outcomes. Mark lesser assumptions inline. Record unresolved choices with the decisions they affect.

## Write the page

Use Markdown with an outcome title and these headings in order. Use at most 350 words. Use a sentence, short list, or compact example under each heading. Link to authoritative detail when needed. Keep task sequence, implementation notes, and conversation history out of the page.

| Heading | Content |
| --- | --- |
| `# <outcome>` | Name the intended effect in the language of the people using it. |
| `## Purpose` | Who needs this, in what situation, and why it matters. |
| `## Behavior` | What happens in a representative case, including the rule that determines the result. |
| `## Boundaries` | What must remain true, constraints on the solution, and material exclusions. |
| `## Evidence` | Observable results that distinguish success from failure. Identify any wider effect that needs evidence from actual use. |
| `## Open decisions` | Include only when needed. State the question and what depends on its answer. |

Read the page as a maintainer making the next decision. Check that the example, boundaries, and evidence imply compatible outcomes. Revise the whole page when feedback changes a term or rule. Report the path, the intended outcome, and any consequential uncertainty. Distinguish proposed interpretations from confirmed choices.

At steps or full, record which interpretation the representative case ruled out and any decision still open.

For framing alone, stop with the page. Use `intent-evaluate` for requested review and refinement. When the meaning changes, name the affected increments and checks in the handoff. Leave plan edits to planning or implementation. Continue to `plan-change` when planning or implementation is in scope.
