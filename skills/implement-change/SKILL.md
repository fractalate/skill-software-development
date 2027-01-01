---
name: implement-change
description: "Implement and verify a requested software change, from a direct request or a local plan. Use for fixes, features, and continuing authorized work through a working result."
---

# Implement change

Read `.local/skill-debug.json` at the project root on entry. Missing means off. For `cost`, `steps`, or `full`, follow [tracking](../skill-debug/references/tracking.md) at entry, at decisions, and on every exit, including blocked work. Suspend capture on invalid settings or a missing collector. Report the gap and continue the task.

Use [local work](../skill-debug/references/local.md) for the work ID and storage checks. For standalone use, reuse the named or uniquely matching ID, or choose an unused lowercase kebab-case ID other than `sessions`. Verify the destination is unlinked, untracked and locally excluded. If unavailable, supply the document in the conversation.

## Establish the next result

1. Read the current request, project guidance, and working tree. Identify the authorized outcome and preserve unrelated edits. A handoff supplies context. Use the user's latest direction to resolve scope, including any cancelled work.
2. Use `.local/work/<work-id>/` at the project root. Keep that ID through preparation, implementation, and verification.
3. Read `INTENT.md` and `PLAN.md` there. For a direct request, use `intent-frame` and `plan-change` to supply missing files. If either skill is unavailable, use a one-page intent of at most 350 words with an outcome title, Purpose, Behavior, Boundaries, Evidence, and any Open decisions. Write a plan with Outcome linking to intent, Fit describing the current path and rationale, and Increments listing the next step with its expected check. A small fix can use a short page and one increment. For a changed or contradictory requirement, use `intent-evaluate` or compare competing readings against an observable case. Reconcile the affected plan before proceeding. Carry out these steps within the implementation request without routine approval pauses.
4. Before editing, compare the current purpose, example, boundaries, and evidence with the planned result and its checks. Do this even when the plan says `[done]`. Reopen affected increments when a promise changed or evidence no longer applies. Use `plan-change` to revise dependencies and checks. A review can change the intent without editing the plan.
5. If the plan has no `[next]` entry, check whether the requested result already holds. Replan an incomplete outcome or resolve the blocker before dependent edits. Trace the `[next]` increment through the actual entry point, callers, state, and effects. Check prerequisites against the project as it stands. Identify the expected result from the intent and a behavior existing callers depend on. Test a counterexample that would distinguish the intended result from a plausible mistake. For a defect, reproduce the failure where practical.

## Build and refine

1. Implement the smallest coherent path that exercises the decision. Use the project's existing contracts and conventions. Follow Thomas and Hunt's tracer bullet practice in [*The Pragmatic Programmer*](https://www.informit.com/store/pragmatic-programmer-your-journey-to-mastery-20th-anniversary-9780135957059) when integration is uncertain. Exercise a real caller early and use its feedback to shape the next step. Remove disposable probes before delivery.
2. Once the path works, apply John Ousterhout's information hiding principle from [*A Philosophy of Software Design*](https://web.stanford.edu/~ouster/cgi-bin/book.php). Read the draft from the caller's entry point. Compare it with a simpler expression of the same rule or a nearby precedent. Trace a failure or plausible change through both. Which details must the caller know? Where would a maintainer change the rule? Revise when the comparison exposes duplicated knowledge, unclear ownership, or needless coupling.
3. For example, a preview and a start operation may share a selection rule while only start changes state. Try two previews, then a start, then another preview. Check whether a change to eligibility would require two edits and whether either caller must know how to undo a mutation. Keep selection and the state transition explicit at their appropriate boundaries.
4. For affected lifecycle or asynchronous paths, follow resource ownership and waiting callers through startup, failure, retry, and shutdown. Where independent effects matter, exercise a stalled participant or a failing callback. Check the agreed recovery and durability guarantees. After a write attempt, verify the state a later reader actually observes.

## Verify and advance

1. Exercise the normal entry point against the expectation established before editing. Run relevant project checks and test a consequential boundary and preserved behavior. Repeat the original reproduction for a fix. Add regression coverage where it protects a specific promise. Rerun affected checks after refinement.
2. Correct a local defect and recheck. If a prerequisite or design assumption fails, revise `PLAN.md` with `plan-change`. If the result meets the written rule but misses the user's purpose, revisit `INTENT.md` with `intent-evaluate`. Preserve agreed behavior and resolve consequential product choices with the user. Continue independent authorized work while a dependency is blocked.
3. Update `PLAN.md` in place after each check. Mark an increment `[done]` with observed evidence once its outcome holds. Use `[blocked]` with the missing decision or prerequisite and the evidence needed to proceed. Keep later increments `[pending]` and advance at most one actionable increment to `[next]`. Continue through the requested scope.
4. Review the complete change against the intention, including shared entry points, failure paths, and affected documentation. Update maintained contracts and instructions where necessary. Check that local work and tracking files stay out of the deliverable.

At steps or full, record the decision after the first working path, the observed check result, and any reason for reopening a commitment.

Report the result, work ID, material decisions, checks actually run, and limits of the observations. Name any remaining blocker and its effect. Stop at the requested increment. Follow the project's review and delivery arrangements within the user's authorization.
