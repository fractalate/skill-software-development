---
name: investigate-question
description: "Resolve a consequential uncertainty through evidence and focused experiments. Use for unexplained behavior, defect diagnosis, feasibility questions, or comparisons whose answer can change a development decision."
---

# Investigate Question

Answer a question well enough to support the decision it affects. Choose the scope and abstraction level from that decision, and bound the investigation by the value of further information.

When supporting another task, keep probes within its scope. For framing or planning, inspect the existing behavior or use an isolated example. Return the evidence to the requesting task. A diagnosis can support a proposed fix. Apply it only when the request includes repair.

## Frame the Question

Identify the observation or uncertainty, the intended behavior, and the next decision. Explain what proceeding with a wrong answer could cost and what further evidence could change. Gather existing evidence before proposing causes. Distinguish facts from reports, interpretations, and assumptions. An unresolved user preference needs discussion; an empirical uncertainty needs evidence. Establish the meaning of the required behavior before asking whether an existing mechanism can realize it.

Build a minimal explanatory model of the relevant concepts, state, dependencies, and causal paths. For unexpected behavior, capture a reproduction, starting conditions, and expected versus observed results. If reproduction is unavailable, state what is known and what evidence is still needed.

## Discriminate Between Explanations

List plausible explanations or alternatives that would lead to different actions. For each important one, identify an observation that could support or contradict it. Prefer a probe that distinguishes competing explanations over one that merely produces more data. Choose its form for the uncertainty: a shared example or reader task can test meaning, while a simulation or runnable probe can test a mechanism. A disposable experiment concentrates on its question; a thin implementation intended to grow into production also needs appropriate integration and verification. Work within the authorized scope.

Preserve a baseline and control relevant starting conditions. Change one meaningful factor when that isolates the question; explain confounding factors when it cannot. Use bounded, reversible experiments where possible and define when to stop, expand the scope, or seek missing access.

Observe the result, update the explanatory model, and choose the next probe from the consequential remaining uncertainty. Reconsider the framing or design if the evidence challenges its assumptions; a feasible local mechanism may still fail the intended contract. Bound the conclusion when the model, input population, or contract expands beyond the probe. Use the project's evidence mechanisms and avoid duplicating observations already retained there. A failure to reproduce limits the conclusion; it does not establish that the reported behavior is impossible.

## Connect Findings to Action

Separate an observed correlation, a supported mechanism, and an unresolved possibility. State how the findings affect the original decision. If a remedy is requested, verify it against the preserved reproduction and relevant surrounding behavior. When an urgent mitigation is needed, distinguish its operational effect from evidence of the underlying cause.

Deliver the answer, supporting observations, remaining uncertainty, and the recommended action. Preserve useful reproductions and observations through the project's agreed practices, suggesting missing arrangements with the user. Fit updates to its existing organization and retention needs. Stop when further investigation would not materially change the requested decision or when a defined limit is reached.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect this skill's name and known version or content fingerprint to the question, examined artifacts, observations, and conclusion. Preserve inconclusive or interrupted investigations so later analysis can distinguish them from supported answers.
