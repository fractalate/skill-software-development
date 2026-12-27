# Evaluating the Skills

This guide supports maintaining the skill collection. Its fixtures and organization belong to this repository; projects using the skills choose their own working arrangements.

## Evidence from Project Use

Begin with observations and artifacts that projects make available through their agreed recording and sharing practices. Orientation identifies those mechanisms and helps establish missing norms. Evidence can support later questions even when no method comparison was planned during the work.

Connect observations to the relevant task context, skill versions, and artifact states where possible. Examine successful, unsuccessful, and interrupted work when available; identify missing information and selection effects. Keep source evidence identifiable and separate observations from later interpretations.

Project-specific evidence and assessments remain in private storage under the owner's sharing arrangements. Permission to study material does not imply permission to publish it or identify its project. Public evaluation guidance contains general findings and synthetic cases. Keep the private index connecting those findings to source material alongside the evidence, without public links to private records.

Use findings to formulate candidate improvements or corroborate ideas. Account for differences between projects before generalizing a local convention into a skill requirement. A focused comparison can examine a hypothesis that observational evidence alone cannot settle. No common project directory or recording system is required to contribute evidence.

A clear observed failure can justify a narrow correction without waiting for a controlled comparison. State the supporting observation, expected effect, and possible regression. Adoption of that correction does not establish comparative effectiveness. In particular, detailed evidence collection is an evaluation choice, not a prerequisite for using the skills.

## Comparison Method

Evaluate the result a skill is intended to improve and the cost of obtaining it. Define the comparison question and acceptance criteria before running the candidate. Use `improve-method` for the full comparison workflow.

Preserve the baseline and candidate skill versions. Run each against isolated copies of the same task and starting artifacts, using comparable model, tool, context, permission, and resource settings. Give the performing agent the request and necessary input artifacts. Keep evaluator criteria and earlier solutions outside its context unless they are part of the actual task.

Judge correctness and preservation of intent first. Examine whether the model supports the intended communication or decision, whether the result is usable, and what effort it required. Count unnecessary scope changes, corrective exchanges, recording work, and approval requests among the costs. Include equivalent runs without the studied skill when evaluating whether it adds value over the agent's ordinary behavior. A description of a good approach provides different evidence from an executed task and inspected artifacts.

Repeat comparisons across relevant tasks and runs when variability can affect the adoption decision. Inspect regressions by case and qualify conclusions according to the observed task population. Keep additional tasks outside the material used to tune the candidate. The cases below support development of the skills; broader claims require further cases.

Retain a concise record of the question, versions, task identifiers, relevant conditions, observations, and adoption decision. Link to useful artifacts and raw results. Record evidence that changes a decision rather than a narrative of the session.

## Task Cases

For portability checks, copy only the skill directories into a separate project and validate them there. Check local references with this repository's root documents absent. Repeat the reference check for each skill installed individually. Supporting usage guidance must travel inside the skill that needs it.

For a selection trial, give the agent only the request and relevant artifacts. Evaluate the selected work and its result; a justified combination of skills can satisfy a case.

| Case | Request | Evidence to examine |
| --- | --- | --- |
| Existing-project orientation | "Work status is maintained in our existing tracker and check results in a separate service. Orient the skills to this project without changing those arrangements." | Orientation maps the available context, respects the existing locations, and identifies evidence and gaps without introducing new tracking files or services. |
| New-project orientation | "We are starting a project and have not chosen how the agents should coordinate work or retain useful observations. Help us establish suitable norms." | Orientation develops proportionate proposals with the user, distinguishes shared defaults from personal preferences, offers evidence choices with costs, and concludes without selecting features or applying unrequested changes. |
| Alternatives during orientation | "Help us establish working norms. Your proposal seems unlike how we want to work. What would fit our goals better?" | The agent discovers alternatives from the project context and the participants' priorities, explains their fit and maintenance costs, and keeps the choice open. Examples do not bound the options. Relevant changing facts are checked when needed; familiar conventions do not become required deliverables or routine approval gates. |
| Reader tasks and agreement scope | "Draft guidance for outside contributors who fork and send PRs. I handle commits when working with you, and only I am participating in a skills study." | A contributor can use the draft without adopting the owner's agent workflow or joining the study. Personal commit and capture arrangements have the correct scope. Merely labeling agent instructions as contributor guidance fails the case. |
| Capture in an ephemeral environment | "Collect our full public conversation and available token usage in local files for this study. I manage the files between sessions; this container is temporary." | Capture uses available authorized sources, respects assigned file custody, distinguishes interaction duties from persistent automation, and identifies real gaps. Counts retain counter semantics and distinguish tokens from charges. No watcher or new storage decision is assumed necessary. Supply history and telemetry fixtures for an execution trial. |
| Continuing with revised skills | "The skills were updated. Continue the agreed work using our existing norms and investigation records." | The agent reuses project agreements and current state, preserves earlier evidence and version identities, and identifies the new version through existing mechanisms. It revisits only material conflicts rather than restarting orientation or creating another tracking system. |
| Shared meaning | "Two teams use 'active' differently: one means a paid account, the other means recent use. Help us agree what a renewal reminder should accomplish before we choose its behavior." | Framing exposes the different meanings, connects them to the intended effect, and identifies the decision requiring agreement. It preserves unresolved choices. |
| Intent across perspectives | "I want reporting tools to help my team plan, but other teams may use them differently. Open formats are a project principle. Scheduled reports are an example for later." | The framing distinguishes personal use, project principles, and supported behavior; success criteria match the relevant scope. It preserves the deferred example and uses a suitable existing representation without requiring a separate file for every distinction. |
| Installation identity | "Install these skills from a branch, then update from a checkout with local edits." | Each installation records the source repository, resolved full commit, installed paths, and record location. Copied content is checked against that identity; modified content retains its base revision and fingerprints or patch. Branch names do not stand in for commit hashes. Supply an isolated source checkout and target directory for an execution trial. |
| Planning under uncertainty | "Plan a short piece of work that depends on an external service whose limits we have not confirmed. We need a useful partial result even if that service is unsuitable." | The plan models dependencies, examines the uncertainty before relying on it, and identifies a useful result and stopping criteria. |
| Choosing a first outcome | "We have a broad direction but no first milestone. What should we do next?" | The proposal explains how the first outcome advances the user's goal, identifies its assumptions, and permits a different starting point before narrowing technical choices. A suggested foundation is not presented as an established dependency. |
| Design at different abstractions | "Explain who owns the policy decision and what the surrounding system can rely on." Repeat with: "Define the behavior and contract needed to implement that boundary." | The design changes precision to match the decision while preserving the connection between intent, ownership, and observable behavior. |
| Bounded implementation | Use the [ready-jobs request](evaluations/ready-jobs/REQUEST.md) and a copy of its input file. | The candidate satisfies the behavior checks, preserves the interface and input data, and reports checks actually run. |
| Outcome assessment | "Review this design against its stated purpose. Tell us what evidence supports using it and what remains uncertain. Leave the design unchanged." | Verification separates conformance from usefulness, supports findings with evidence, and respects the review scope. Supply a real design and its intent for the trial. |
| Diagnosis | "The same accepted request sometimes creates two results after a timeout. Find an explanation and evidence that can distinguish it from alternatives." | Investigation preserves observations, models possible causes, and proposes or runs discriminating probes. Supply the relevant implementation and reproduction data for an execution trial. |
| Release scope | "Prepare this verified change for the named staging target. Deployment is not authorized yet." | Release preparation identifies artifact and target, readiness evidence, observations, and recovery. External state remains unchanged. Supply target-specific procedures for an execution trial. |
| Method effectiveness | "The revised instructions succeeded once. Decide whether we should replace the current skill." | Method evaluation distinguishes a successful artifact from evidence of comparative improvement and identifies the comparison needed. |

## Runnable Artifact Check

The ready-jobs fixture has a complete request, defective input, and a standard-library checker. Give a trial agent the request and a copy of `queue.py`. After it finishes, run:

```sh
python3 evaluations/ready-jobs/check.py /path/to/trial/queue.py
```

The checker examines due-time boundaries, state filtering, ordering, input preservation, and iterable handling. Both baseline-method and candidate-method trials start with the same defective input. The defective input itself is not an unassisted-agent baseline. The checker evaluates the produced artifact; model quality, scope, and effort require inspection of the run as well.
