---
name: intent-evaluate
description: "Evaluate and refine an existing software intention in INTENT.md. Use to test whether the stated purpose, behavior, constraints, and evidence support a decision, or to reconcile feedback and discoveries with the intended outcome."
---

# Evaluate intent

Read `.local/skill-debug.json` at the project root on entry. Missing means off. For `cost`, `steps`, or `full`, follow [tracking](../skill-debug/references/tracking.md) at entry, at decisions, and on every exit, including blocked work. Suspend capture on invalid settings or a missing collector. Report the gap and continue the task.

Use [local work](../skill-debug/references/local.md) for the work ID and storage checks. For standalone use, reuse the named or uniquely matching ID, or choose an unused lowercase kebab-case ID other than `sessions`. Verify the destination is unlinked, untracked and locally excluded. If unavailable, supply the document in the conversation.

## Establish the decision

1. Resolve the work ID to `.local/work/<work-id>/INTENT.md`. If none exists, identify the missing input. When framing is in scope, use `intent-frame` or write the page in the format below before reviewing it.
2. Read the whole page, the user's latest direction, and the relevant project agreements. Inspect the applicable contracts, callers, and checks. Read the sibling `PLAN.md` if present to identify commitments that depend on the intent. Establish which decision this page must support.
3. Identify what the user settled, what the page assumes, and what the system currently does. A surprising implementation can expose a constraint or a defect. Establish which before changing a promise.

## Challenge the interpretation

Use the sense-making approach in Abby Covert's [*How to Make Sense of Any Mess*](https://www.howtomakesenseofanymess.com/). Put the intended effect alongside current conditions and test the language against a decision a reader must make.

1. Choose a representative use and a variation that could reverse the judgment. Derive the expected result from the user's purpose and constraints independently of the page. Then predict the result from the page alone. Compare the two, including what must stay true after a failure or retry when relevant.
2. Try two plausible readings of a consequential term. Identify the first observable behavior on which they disagree. For example, "latest location" could mean latest arrival or highest source revision. Trace a delayed older update after a newer one. A display showing the same location in both cases can still conceal a difference in what the next update may replace.
3. Check whether the evidence would distinguish success from that counterexample. Separate observable software behavior from effects that require observation in use. Where practical, have the intended reader apply the page to the disputed case. Report a walkthrough as a walkthrough and attribute actual feedback to its source.
4. Trace any contradiction to the smallest decision it affects. Resolve factual gaps from available evidence. For competing priorities, explain the consequences and recommend a choice. Ask only when a consequential commitment depends on an answer the user must supply.

## Refine and recheck

For a review-only request, return findings and proposed wording. Otherwise refine the existing page in place within the requested scope. Preserve agreed commitments. Correct the underlying interpretation across all affected sections. Mark provisional claims inline and keep unresolved choices explicit.

Use one Markdown page, at most 350 words.

- `# <outcome title>` names the intended result.
- `## Purpose` identifies who benefits and why.
- `## Behavior` gives a representative case and the rule it illustrates.
- `## Boundaries` states constraints, exclusions, and invariants.
- `## Evidence` gives observable success conditions and distinguishes wider effects.
- `## Open decisions` appears only when needed. State what depends on each choice.

Replay the cases against the revised page. Check that a reader can distinguish permitted outcomes, identify the next decision, and see what remains open. Keep implementation tactics and review history outside the page.

At steps or full, record the counterexample, the rule it changed or confirmed, and the affected plan entry.

Report the path, substantive refinements, evidence, and limits of the judgment. Name any affected plan commitment and the smallest useful step the intent supports. For a changed rule, identify the exact checks, dependencies, and completed claims that need revalidation. Revise the plan only when planning or implementation is in scope. Stop at evaluation unless the request also covers planning or implementation. In that case, carry the refined intent and unresolved constraints into `plan-change` or `implement-change`.
