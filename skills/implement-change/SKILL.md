---
name: implement-change
description: "Create or change working artifacts while preserving intended behavior, contracts, and design decisions. Use when the requested outcome requires implementation or an existing design is ready to be realized."
---

# Implement Change

Carry the intended outcome into working artifacts. Establish enough of the design to make the requested change correctly, and use implementation feedback to refine the understanding.

## Locate the Change

Read the applicable project guidance and inspect the relevant artifacts, callers, contracts, and checks. Identify the behavior to change, behavior to preserve, and the boundary that owns the decision. Reuse existing context, organization, and design; surface missing decisions that would materially affect the result. Use the current request and corrections to determine what remains authorized. After an interruption, inspect actual changes; a cancelled related action stays cancelled.

For continuing work, start from its actionable entry and follow the relevant model sections or contracts on demand. Required project guidance still applies; reconstructing archived conversations or loading every design document is not a prerequisite to implementation.

Build a compact model of the path being changed: inputs, state, decisions, effects, and the result visible to its consumers. Trace a representative input through the proposed owners and compare dependency directions with the relevant application model. Check shared entry points, resources, and names against the application's purpose, including when only its first capability is implemented. Keep the detail local unless evidence shows that a wider change is necessary.

## Implement a Coherent Result

Follow suitable project conventions and preserve unrelated work. Keep rules with their owners and hide implementation choices behind useful interfaces. Prefer existing abstractions that fit; justify new dependencies or generalization by the actual requirements.

Choose increments whose result and consequential decisions can be examined together. Where uncertainty spans an integration boundary, a thin working path can expose it before substantial elaboration. If independent uncertainties accumulate, revise the increment or insert a useful checkpoint. Treat exploratory shortcuts according to their intended lifetime and prevent disposable assumptions from silently becoming production contracts.

When implementation contradicts the design, examine whether the model, chosen structure, or implementation is wrong. Make the smallest justified adjustment. If the model cannot support the intended result in practice, stop dependent elaboration, explain the evidence, and redirect the next work into a scoped model revision and replanning. Continue independent authorized work where useful. Bring consequential discoveries back to the authoritative model or requirements instead of quietly changing their meaning; resume dependent implementation from the revised model and commitments.

## Refine the Working Structure

Read the working draft as a maintainer before presenting it as complete. Follow the ordinary path and a consequential failure or plausible nearby change without relying on the implementation conversation. Locate the rules, explain their owners, and identify what a caller must understand. Revise places where several unrelated decisions or state transitions must be reconstructed together. Keep refinement bounded by the requested change and observable difficulty, rather than rewriting stable code to a preferred style.

Use direct control flow and names that explain purpose. Separate knowledge that changes for different reasons; evaluate a helper or interface by the understanding it removes from its caller. Make ownership of mutable values and important lifecycle states apparent. Short files, additional layers, and formatting alone do not establish clarity. Exercise a realistic next consumer or change to expose accidental coupling without building speculative extension points.

For affected asynchronous or lifecycle boundaries, follow startup, normal work, failure, and stopping through states, resources, and waiting callers. Include an alive participant making no progress when that can defeat the claimed behavior. Inspect actual call order and error paths when effects are meant to be independent. Match waiting, loss, retry, and recovery to the agreed policy; completion of an attempt need not mean its result was saved. Choose proportionate checks and rerun those affected by refinement.

## Verify and Finish

Use the project's checks and targeted observations to verify the intended behavior and significant regressions. Where a defect is involved, preserve a reproduction and demonstrate the changed result when practical. Add or update checks when they provide meaningful protection; choose verification effort according to the change's consequences.

Run the checks you report and distinguish observed results from expectations. Review the whole change for unintended effects, unnecessary complexity, and application fit. Check public entry points, shared resources, and operator settings for accidental first-feature or internal-tuning assumptions. Review documentation through its readers' tasks and agreed purposes; concise setup may belong in an existing overview, while progress and verification use the agreed work/evidence channel. Correct a mistake directly rather than automatically creating a permanent project rule.

Update relevant maintained documentation, including factual descriptions made stale by implementation. Follow the project's practices for scaffolding, status, and evidence retention; propose missing conventions with the user instead of creating a default documentation or logging structure.

Deliver the working artifacts, explain material design changes, summarize verification and its limits, and identify any unresolved blockers. Follow the applicable review and commit arrangements: a workflow mentioning commits does not by itself identify who should make them or when. Complete the authorized implementation scope without treating separate deployment or publication as implied.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect this skill's name and known version or content fingerprint, the identifiable change, and actual check results. Preserve failed or interrupted work and unknown outcomes as such, using the project's existing mechanisms.
