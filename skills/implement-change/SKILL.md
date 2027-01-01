---
name: implement-change
description: "Create or change working artifacts while preserving intended behavior, contracts, and design decisions. Use when the requested outcome requires implementation or an existing design is ready to be realized."
---

# Implement Change

Carry a need or idea through planning, implementation, and validation. For an authorized change, do the work in the project and use what the working result reveals to improve the solution. Repeat the steps as needed. A small fix can take one pass.

Check what the user asked you to implement. A plan, approved requirement, or handoff supplies context for that work. If the active request is to frame, plan, design, or review, use implementation knowledge to support that result and leave the project unchanged unless a specific edit is requested. When the user requests implementation, complete the requested change and its checks without pausing for routine phase approvals. Stop at the requested increment.

## Understand the Need

Read the applicable project guidance and inspect the relevant artifacts, callers, contracts, and checks. Identify the behavior to change, behavior to preserve, and the boundary that owns the decision. Reuse existing context, organization, and design; surface missing decisions that would materially affect the result. Use the current request and corrections to determine what remains authorized. After an interruption, inspect actual changes; a cancelled related action stays cancelled.

For continuing work, start from its actionable entry and follow the relevant model sections or contracts on demand. Required project guidance still applies; reconstructing archived conversations or loading every design document is not a prerequisite to implementation.

Choose a concrete use that would show the user the change matters. Establish the expected result and a behavior to preserve from the request, contracts, or existing callers. Trace the input through the relevant decisions, state, and effects. Check shared entry points, resources, and names against the application's purpose, including when only its first capability is implemented.

## Plan the Next Change

Choose the smallest useful path through the project that can demonstrate the outcome or resolve the uncertainty that matters most. Identify what to change, what would make the approach fail, and how to check the result. For a defect, reproduce the failure when practical. For a new capability, try a representative caller or example before committing to a shared interface. Check the target environment and dependencies before relying on them.

Keep planning scratchwork in the user's local work directory. Verify that any planning files are outside the repository or locally excluded and untracked. Keep them out of commits. Reuse the current entry and update the next action, open choices, and completion evidence as findings change the plan. If no suitable directory is available, plan in the conversation and continue the authorized work. A short plan can be a single sentence.

## Implement a Coherent Result

Follow suitable project conventions and preserve unrelated work. Keep rules with their owners and hide implementation choices behind useful interfaces. Prefer existing abstractions that fit; justify new dependencies or generalization by the actual requirements.

Choose increments whose result and consequential decisions can be examined together. Where uncertainty spans an integration boundary, a thin working path can expose it before substantial elaboration. If independent uncertainties accumulate, revise the increment or insert a useful checkpoint. Treat exploratory shortcuts according to their intended lifetime and prevent disposable assumptions from silently becoming production contracts.

When implementation contradicts the design, examine whether the model, chosen structure, or implementation is wrong. Make the smallest justified adjustment. If the model cannot support the intended result in practice, stop dependent elaboration, explain the evidence, and redirect the next work into a scoped model revision and replanning. Continue independent authorized work where useful. Bring consequential discoveries back to the authoritative model or requirements instead of quietly changing their meaning; resume dependent implementation from the revised model and commitments.

## Refine the Working Structure

As soon as the first path works, revisit a consequential choice before building on it. Even when checks pass, ask what the working code reveals that was hard to see in the plan. Read from the caller's entry point without relying on the implementation conversation. Look for a distinction the code introduced, a rule expressed twice, or knowledge the caller must supply.

* For new code, sketch a simpler way to express the same behavior. Try the same caller or example with both designs. What must the caller know, and where would a maintainer change the rule?
* For established code, compare a similar caller with a case where the pattern differs. Trace the contracts and consequences that explain the difference. Use the precedent that fits this change.

Follow a consequential failure or plausible nearby change through the draft. Revise when the comparison exposes a concrete cost, such as a caller having to reconstruct state or a maintainer having to update two independent rules together. Keep a sound choice when the alternative adds work without benefit. Scale the exercise to the change. A small edit may need only a reread of the expression and its caller.

Use direct control flow and names that explain purpose. Separate knowledge that changes for different reasons; evaluate a helper or interface by the understanding it removes from its caller. Make ownership of mutable values and important lifecycle states apparent. Short files, additional layers, and formatting alone do not establish clarity. Exercise a realistic next consumer or change to expose accidental coupling without building speculative extension points.

For affected asynchronous or lifecycle boundaries, follow startup, normal work, failure, and stopping through states, resources, and waiting callers. Include an alive participant making no progress when that can defeat the claimed behavior. Inspect actual call order and error paths when effects are meant to be independent. Match waiting, loss, retry, and recovery to the agreed policy; completion of an attempt need not mean its result was saved. Choose proportionate checks and rerun those affected by refinement.

## Validate and Finish

Return to the original use. Exercise the changed path through its normal entry point and compare the observed result with the expectation established before editing. Check significant regressions using project checks and targeted observations. For a defect, repeat the reproduction. Add or update checks when they provide meaningful protection.

Use the result to decide what to do next. Fix a local defect and rerun affected checks. Replan when an assumption about feasibility or dependencies fails. If the behavior meets the specification but misses the user's purpose, revisit the interpretation and resolve consequential differences before continuing. Check the revised result against the need.

Run the checks you report and distinguish observed results from expectations. Review the whole change for unintended effects, unnecessary complexity, and application fit. Check public entry points, shared resources, and operator settings for accidental first-feature or internal-tuning assumptions. Review documentation through its readers' tasks and agreed purposes; concise setup may belong in an existing overview, while progress and verification use the agreed work/evidence channel. Correct a mistake directly rather than automatically creating a permanent project rule.

Update maintained documentation, including factual descriptions made stale by implementation. Carry lasting contracts and rationale into the appropriate project artifacts. Close or update local work state according to the user's retention practices. Check that planning files are excluded from the deliverable.

Deliver the working artifacts, explain material design changes, summarize verification and its limits, and identify any unresolved blockers. Follow the applicable review and commit arrangements: a workflow mentioning commits does not by itself identify who should make them or when. Complete the authorized implementation scope without treating separate deployment or publication as implied.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect this skill's name and known version or content fingerprint, the identifiable change, and actual check results. Preserve failed or interrupted work and unknown outcomes as such, using the project's existing mechanisms.
