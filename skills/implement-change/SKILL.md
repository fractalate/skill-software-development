---
name: implement-change
description: "Create or change working artifacts while preserving intended behavior, contracts, and design decisions. Use when the requested outcome requires implementation or an existing design is ready to be realized."
---

# Implement Change

Carry the intended outcome into working artifacts. Establish enough of the design to make the requested change correctly, and use implementation feedback to refine the understanding.

## Locate the Change

Read the applicable project guidance and inspect the relevant artifacts, callers, contracts, and checks. Identify the behavior to change, behavior to preserve, and the boundary that owns the decision. Reuse existing context, organization, and design; surface missing decisions that would materially affect the result. Use the current request and corrections to determine what remains authorized. After an interruption, inspect actual changes; a cancelled related action stays cancelled.

For continuing work, start from its actionable entry and follow the relevant model sections or contracts on demand. Required project guidance still applies; reconstructing archived conversations or loading every design document is not a prerequisite to implementation.

Build a compact model of the path being changed: inputs, state, decisions, effects, and the result visible to its consumers. Connect it to the broader intention. Keep the detail local unless evidence shows that a wider change is necessary.

## Implement a Coherent Result

Follow suitable project conventions and preserve unrelated work. Keep rules with their owners and hide implementation choices behind useful interfaces. Prefer existing abstractions that fit; justify new dependencies or generalization by the actual requirements.

Choose increments that produce meaningful evidence and keep the whole change understandable. Where uncertainty spans an integration boundary, a thin working path can expose it before substantial elaboration. Treat exploratory shortcuts according to their intended lifetime and prevent disposable assumptions from silently becoming production contracts.

When implementation contradicts the design, examine whether the model, chosen structure, or implementation is wrong. Make the smallest justified adjustment. Bring consequential discoveries back to the relevant design or requirements instead of quietly changing their meaning.

## Verify and Finish

Use the project's checks and targeted observations to verify the intended behavior and significant regressions. Where a defect is involved, preserve a reproduction and demonstrate the changed result when practical. Add or update checks when they provide meaningful protection; choose verification effort according to the change's consequences.

Run the checks you report and distinguish observed results from expectations. Examine the final change for unintended effects and unnecessary complexity. Update relevant documentation where maintained by the project. Follow its practices for implementation scaffolding, status, and evidence retention; propose missing conventions with the user instead of creating a default documentation or logging structure.

Deliver the working artifacts, explain material design changes, summarize verification and its limits, and identify any unresolved blockers. Follow the applicable review and commit arrangements: a workflow mentioning commits does not by itself identify who should make them or when. Complete the authorized implementation scope without treating separate deployment or publication as implied.

Where agreed capture is available, connect this skill's name and known version or content fingerprint, the identifiable change, and actual check results. Preserve failed or interrupted work and unknown outcomes as such, using the project's existing mechanisms.
