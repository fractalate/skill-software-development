---
name: work-plan
description: "Write or revise PLAN.md when the user requests an implementation plan or implementation needs one. An explicit intent-frame or frame-intent request to plan the next step ends with INTENT.md."
---

# Work plan

Start only for a requested implementation plan or as part of authorized implementation. When the user selects framing to decide what comes next, finish with the intention even if the request uses the word "plan". A separate request for a plan, such as "now give me the implementation steps", starts this skill.

Read `.local/skill-debug.json` at the project root on entry. Missing means off. For `cost`, `steps`, or `full`, follow [tracking](../skill-debug/references/tracking.md) at entry, at decisions, and on every exit, including blocked work. Suspend capture on invalid settings or a missing collector. Report the gap and continue the task.

Use [local work](../skill-debug/references/local.md) for the work ID and storage checks. For standalone use, reuse the named or uniquely matching ID, or choose an unused lowercase kebab-case ID other than `sessions`. Verify the destination is unlinked, untracked and locally excluded. If unavailable, supply the document in the conversation.

Use `.local/work/<work-id>/` at the project root.

Read the current request, project instructions, `INTENT.md`, and any existing `PLAN.md` in that directory. Keep the same work ID for all nested steps. If intent is missing, use `intent-frame` to establish it from the request. If framing is unavailable, write a one-page intent of at most 350 words with an outcome title, Purpose, Behavior, Boundaries, Evidence, and any Open decisions. When meaning or success criteria are in doubt, use `intent-evaluate` or test the competing readings against a boundary case. Preserve settled behavior and mark open choices. If a dependency is unresolved, mark dependent work blocked and plan only the independent step or investigation that can proceed. Preserve the user's selected scope and distinguish examples from requirements.

## Check feasibility

1. Trace the representative behavior from `INTENT.md` through the actual entry point, decisions, state, and effects. Locate the responsible code, contracts, and checks. Confirm target versions, resources, and access where the approach depends on them.
2. Walk a boundary or failure case through the same path. Identify what must remain true for existing callers. Compare the simplest compatible change with a plausible alternative by tracing where each would put the rule and what each caller would need to know.
3. If the model cannot express the required behavior, name the missing concept or conflicting contract. Make resolving that mismatch the next dependent outcome. If feasibility is uncertain, specify a bounded probe with a prediction and a result that would change the approach. Mark disposable probes explicitly.
4. Choose the smallest useful increment that demonstrates the outcome or resolves a consequential uncertainty. Prefer an integrated path through the real caller when the risk spans components. For each prerequisite, explain what fails without it. Move optional preparation out of the critical path.
5. Derive checks from the intent and existing obligations. Include the original use, a consequential variation, and a preserved behavior where applicable. Schedule a review of the first working structure before extending it. Identify the decision that the review should revisit.

For example, if a queue must skip delayed jobs, first trace how a worker selects a job when the oldest one is delayed and a newer one is ready. A test with only ready jobs cannot distinguish the two policies. A new scheduler is a prerequisite only if the existing selection path cannot enforce the required behavior. For a resource constraint, bound the worst case. Buffering a million 4 KiB records exceeds a 1 MiB working budget. Test an incremental path against that limit.

## Write PLAN.md

Reconcile the active plan in place. Carry forward verified outcomes and constraints that still apply. Use this Markdown structure, replacing placeholders with concrete details. Keep small changes to one increment.

```markdown
# <change title>

## Outcome
[Intent](INTENT.md) -- <scope of this change, preserved behavior, completion condition>

## Fit
<current path and relevant code or contract references>
<chosen approach, constraint and reason for the choice>

## Increments
1. [next] <observable result> -- <prerequisite if any> -- <check and expected result>
2. [pending] <observable result> -- <dependency and why> -- <check and expected result>

## Decisions
- <open question, affected increment, decision owner, evidence needed and resulting choices>
```

Use at most one `[next]` for an actionable increment. Use `[pending]` for later work, `[blocked]` for a missing decision or prerequisite, and `[done]` with observed evidence for completed work. Omit `Decisions` when empty. Link to authoritative contracts instead of duplicating them.

Check that the next increment can start with available resources. Walk through an adverse result and show where it would redirect the plan. Compare each increment and check with the current intent. If a changed rule invalidates earlier evidence, reopen the affected increment and its dependents. Keep a completed claim only when the evidence still establishes the current result.

At steps or full, record the constraint that shaped the next increment and the observation that would redirect it.

Report both file paths, the next outcome, and the expected check. If no increment is actionable, give the blocking decision and evidence needed. Stop for a planning request. When implementation is requested, continue with `work-implement` using the same work ID.

The feasibility walk follows Abby Covert's comparison of current and intended conditions. The integrated path and disposable probe apply the tracer bullets and prototypes in Thomas and Hunt's [*The Pragmatic Programmer*](https://www.informit.com/store/pragmatic-programmer-your-journey-to-mastery-20th-anniversary-9780135957059). The comparison of caller knowledge applies John Ousterhout's [*A Philosophy of Software Design*](https://web.stanford.edu/~ouster/cgi-bin/book.php).
