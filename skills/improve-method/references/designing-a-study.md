# Designing a Study

Use this reference when choosing a focused comparison, measurement protocol, or analysis. Its purpose is to make observations support the decision being made. It does not prescribe a research platform, telemetry source, project layout, statistical test, or required study for ordinary development.

## Question, Claim, and Unit

State the decision, the candidate change, and its expected effect. For example: does a responsibility walkthrough help an implementer extend an application without moving unrelated rules, while preserving behavior and acceptable effort? Define what result would count against the explanation and what improvement would matter in practice.

Choose the kind of evidence needed. Observations from use can reveal a failure or suggest a correction. A controlled comparison can examine whether an instruction contributed to an outcome. A reader task can examine understandability. Accurate capture alone establishes none of those causal or usefulness claims.

Identify the experimental unit: the task/run or participant assigned to a condition, for example. Responses, edits, and tests within that unit are usually dependent observations, not additional replications. Repeated work in one growing conversation carries prior learning. State the task population to which the conclusion is intended to apply and how the selected tasks represent it.

Selection for observation differs from assignment to baseline or candidate. A sample of available projects can support case-specific findings without representing all software work. Keep unsuccessful and interrupted work visible within the agreed scope; studying only completed successes creates selection bias.

## Define Measurements Before Comparing Results

Operationalize qualities as observable tasks and criteria. Correctness can use requirements and independent examples. Understandability can use a reader finding a rule, explaining a transition, or carrying out a small change. Ownership can use the knowledge and responsibilities that a change crosses. Examine corrective exchanges and user-supplied decisions when evaluating how the method contributed. Distinguish new learning or a changed preference from repair of an avoidable misunderstanding; fewer exchanges can also indicate that disagreement remained hidden. Define observations of whether feedback changes later behavior as well as the final artifact.

For each important measure, establish:

| Item | Meaning |
| --- | --- |
| Definition and unit | What is observed; its scale, boundaries, and denominator. |
| Source and coverage | Which artifact, event, counter, or reviewer observation supplies it and what is missing. |
| Collection and derivation | Who records it, when, and how raw values become a result. |
| Decision criterion | What difference would justify adoption, concern, or further study. |

These definitions can live in existing study records; a new schema or file is unnecessary. Use criteria that distinguish task success from polished presentation. File count, code length, test count, and the existence of a plan are descriptions; they do not by themselves measure maintainability or method value. Ordinal reviewer ratings need explicit anchors and interpretation, not treatment as precise ratios.

Verify measurement capability with a small pilot where needed: correct task/source identity, capture categories and windows, counter units/overlap, duplicate handling, and known missingness. Pilot judgment criteria too: use common calibration examples separate from the main cases, including supported, incomplete, and contradictory artifacts, to check whether observers distinguish supported interpretation from polished presentation, productive discovery from avoidable repair, and observed behavior from inference. For reader tasks, judge fidelity to the supplied documents separately from the documents' correctness. Specify whether detecting gaps or contradictions is part of the reader's task; accurately restating an incompatible promise does not establish that the promise holds. Record consequential disagreements and refine ambiguous criteria before depending on ratings. Configuration describing stats-only capture does not prove that bodies are excluded. Do not replace unavailable measurements with zero. Declare whether pilot runs are included in the analysis; retain consequential protocol changes rather than quietly tuning the criteria to fit their results.

Follow the relevant parties' collection and sharing arrangements. Personal analytics, project reporting, and method evaluation can have independent purposes and recipients. An evaluation question does not authorize collecting every user's conversation or installing infrastructure. Preserve useful source values and derivation provenance within the agreed retention limits. Retain corrections in a way that distinguishes them from the original observations.

## Arrange Comparable Runs

Identify the baseline and candidate content precisely, including local variants. Use equivalent requests and isolated starting artifacts. Record relevant conditions such as model/tool versions, permissions, context, resource limits, and user help where available. If a condition cannot be held comparable, describe the difference and the interpretation it prevents.

Before freezing inputs, examine whether each task supports the contrast it is meant to provide. Trace an adequate-model control's consequential promises through representative success and adverse paths, checking consistency with its intent and supplied facts. Distinguish inherited defects from changes the performing agent introduces. If a defect is discovered after main runs begin, preserve the original inputs and observations, qualify the affected comparison, and identify any repaired variant separately. Reusing an agreed model and detecting a genuine contradiction are different behaviors; an adequate-control label is not evidence that revision would be unnecessary.

Compare within the same task or relevant task groups where appropriate. Grouping by task, runtime, or other known sources of variation can keep those differences from obscuring the method comparison. Randomize assignment/order or counterbalance it where feasible. Record constraints rather than implying randomization occurred. Isolation also prevents earlier solutions and evaluation criteria from leaking into later performing contexts. Hide method identity from reviewers where feasible when knowledge of the condition could affect ratings.

A narrowly changed instruction is easier to interpret. When changing a bundle, evaluate that bundle and avoid attributing its effect to one paragraph. Include an equivalent run without the studied skill when the question is whether the skill adds value over ordinary agent behavior. A known-defective starting artifact is not an unassisted-agent baseline.

Choose repetition and a stopping rule before judging candidate results. The budget, desired precision, plausible variability, and consequences of the decision determine what is proportionate. Stopping at the first favorable result can give a misleading picture. An exploratory budget-limited study can report bounded observations instead of an unsupported general improvement claim. Reserve tasks outside tuning when seeking evidence of broader applicability.

## Record and Analyze the Observations

Keep the unit/condition, task and artifact identity, actual outcome, relevant conditions, user intervention, and measurement coverage connected. Distinguish raw observations, derived totals, and qualitative judgments. A failed run, a disabled category, an unselected task, an unavailable source, and zero measured usage mean different things. State how interrupted or invalid runs enter the analysis; do not silently discard adverse results. A task failure and an unrelated environment failure may warrant different judgments while both remain reported.

Review correctness and intent preservation before efficiency. Inspect outcomes by task and condition; examine paired differences where the design supports them. Show variation and exceptions rather than only a pooled mean. Explain whether a practical gain is large enough to matter and what it costs in other cases. For resource figures, preserve counter semantics and distinguish whole-run cost from unsupported per-activity allocation. Collection effort can change the work being observed and belongs among the study's costs.

Use uncertainty estimates or statistical tests only with a design and data that support their assumptions, accounting for dependence within tasks or participants. Choose the analysis for the question and scale, rather than selecting a test after seeing which one yields a favorable result. Report the magnitude and limits of a difference; a significance threshold alone is not an adoption criterion. With too few independent observations, describe the observed cases and uncertainty rather than manufacturing precision. Qualitative failure explanations can be more useful than an unjustified numerical ranking.

Check alternative explanations: did the measure capture the intended quality, did conditions or assistance differ, did reviewers know the desired answer, and does the task set cover the claimed context? Distinguish a corrected failure, observed follow-up, and evidence that a method reliably improves outcomes. Adopt, revise, reject, or gather evidence with those limits explicit.

## Further Reading

* Claes Wohlin et al. [Experimentation in Software Engineering](https://link.springer.com/book/10.1007/978-3-662-69306-3), second edition, 2024. The publisher describes a process covering scoping, planning, execution, analysis, and presentation, with research-design selection and validity considerations. These subjects fit comparisons of development methods and tools.
* NIST/SEMATECH [Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/): [measurement process characterization](https://www.itl.nist.gov/div898/handbook/mpc/mpc.htm), [experiment steps](https://www.itl.nist.gov/div898/handbook/pri/section1/pri13.htm), [choosing a design](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3.htm), and [analysis](https://www.itl.nist.gov/div898/handbook/pri/section4/pri4.htm). This freely readable engineering reference provides practical material on measurement and designed comparisons; its examples need adaptation to software and agent work.
