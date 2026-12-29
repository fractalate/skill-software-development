---
name: verify-outcome
description: "Evaluate whether an artifact meets its requirements and supports the intended outcome. Use for acceptance checks, testing, or review when a decision about correctness, usefulness, or readiness needs evidence."
---

# Verify Outcome

Gather evidence that supports a decision about the result. Match the checks and the strength of the conclusion to the intended outcome, abstraction level, and consequences of being wrong.

## Establish the Claim

Identify what is being evaluated, its version or state, the requirements, and the desired effect. Distinguish conformance to a specification, usefulness in context, and understandability for the next maintainer. Clarify a missing criterion if it prevents a meaningful judgment.

Model the relevant path from inputs or interpretation to observable effects. Identify rules, interfaces, assumptions, and context that could break the claimed connection. Use this model to select checks and explain gaps in the evidence.

## Gather Discriminating Evidence

Derive expected results from requirements, independent examples, authoritative behavior, or other suitable references. Avoid deriving the expected answer solely from the implementation being evaluated.

Select representative normal, boundary, and failure situations according to their consequences. Check interactions and external effects where local results cannot establish the claim. For a communication artifact, examine whether its intended consumers can interpret it and make the relevant decision. Treat an agent's prediction of another person's understanding as a hypothesis.

For code structure, use reading and change tasks: locate a rule, explain its owner and state transitions, follow a failure, or trace a realistic small extension. Check what knowledge callers need and whether mutable state has a clear owner. Evaluate the whole affected change, including documentation audiences, shared resources, and operator configuration. Code length, file count, formatting, and passing test counts do not establish these qualities. Distinguish an author's walkthrough from an independent reader's observed success.

Where a claim depends on lifecycle or effect independence, follow waiting callers and resources through startup, failure, and stopping. Test sustained failure or an alive participant making no progress when relevant. Inspect what a thrown callback or failed side effect can prevent, and distinguish a completed attempt from a successful or durable result. Derive the expected behavior from the agreed policy rather than assuming every system needs retry, loss, or a timeout.

Reuse existing checks and create additional ones when they materially improve confidence. Automation is useful for repeatable checks; observation and structured feedback can establish qualities that those checks do not capture. Keep the effort proportionate to the decision.

For a proposed improvement, establish the previous result and compare under comparable conditions. Define the observation or threshold that would change the judgment. Record unexpected outcomes rather than adjusting the criterion to fit the result.

## Deliver a Bounded Judgment

Report the claim, observations, important failures, and limits on what the evidence establishes. Separate checks actually executed from checks only proposed. Identify whether remaining uncertainty blocks the intended use or can be observed later.

Provide actionable findings tied to behavior and consequences through the project's agreed communication mechanism. Stay within the requested review or verification scope; perform fixes when they are also authorized. Preserve relevant evidence using the project's available reporting and retention practices so later work can examine the observed result. Suggest missing arrangements with the user; an assessment does not require a new report file or evidence store.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect this skill's name and known version or content fingerprint, the evaluated artifact state, and actual observations. Preserve failures, unexecuted checks, and inconclusive judgments distinctly so later studies can interpret the evidence.
