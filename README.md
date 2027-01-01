# Skills for Software Development

These skills turn a software need into a testable intention, a plan for a bounded change, and working software. Each step leaves the next contributor enough context to check the decision against the user's purpose.

| Skill | Use it to | Result |
| --- | --- | --- |
| [intent-frame](skills/intent-frame/SKILL.md) | Clarify a feature, defect, or change of direction | One page in INTENT.md |
| [intent-evaluate](skills/intent-evaluate/SKILL.md) | Test the meaning of an intention and refine it with evidence | A revised INTENT.md and explicit open decisions |
| [work-plan](skills/work-plan/SKILL.md) | Choose a feasible increment and its checks | A runnable next step in PLAN.md |
| [work-implement](skills/work-implement/SKILL.md) | Carry out the requested change | Working artifacts and observed verification results |
| [skill-debug](skills/skill-debug/SKILL.md) | Control or inspect local experimental tracking | Settings and a coverage report |
| [skill-debug-evaluate](skills/skill-debug-evaluate/SKILL.md) | Study a skill's contribution in this collection | A private assessment and a candidate experiment |

## Working in a project

Use the project root as the base for `.local/`. For example, a queue preview has its own directory.

```text
.local/
  work/
    queue-preview/
      INTENT.md
      PLAN.md
  skill-debug.json
  debug/
    queue-preview/
      session-a/
        events.json
```

Use the same work ID across conversations and skills. "Use intent-frame to plan the next step" asks for the next intended outcome in `INTENT.md`. A separate request for implementation steps calls for `work-plan` and `PLAN.md`. A request to implement includes the preparation and checks needed to finish the authorized scope. A direct fix can take one pass. When a check reveals a mistaken assumption, revise the affected decision and continue from there.

See [Development flow](DEVELOPMENT.md) for the file formats and handoffs, and [Evaluation](EVALUATION.md) for maintainer trials. Tracking is opt-in. Each skill reads the local setting at entry. Missing settings mean off.

## Tracking skill use

Ask `skill-debug` to set the level for this checkout. Use `cost` for native token usage, `steps` to add decisions and checks, or `full` to include public messages and tool exchanges. Use `off` to stop new collection. These levels retain skill and run identifiers for attribution when enabled.

The foreground collector uses Python 3.8+ on POSIX. Token usage and transcripts require an authorized export for the named session. See the [source and checkpoint format](skills/skill-debug/references/tracking.md). Without an export, the skill records the available markers and reports missing data. For work without an ID, use the `sessions` directory in place of the work ID.

Use `skill-debug-evaluate` in this repository with the selected logs and, when available, a copy of the project. Keep its assessment in `.local/studies/<study-id>/ASSESSMENT.md`.

## Installation

From a checkout, run `python3 scripts/install.py` to install the collection in `$CODEX_HOME/skills` (default `~/.codex/skills`). Use `--dest PATH` for a different skills directory. The installer can record existing copies that match the checkout. Use `--update` to replace a verified installation and `--verify` to check the installed files against the record.

The installer writes `.skill-software-development-installation.json` beside the skill directories. It records the source, full base commit, local modification status, installed paths, and SHA-256 fingerprints. Updates preserve earlier records in `history`. For a source without Git history, the commit and modification status are null.

Install the skill directories with the host's supported mechanism, preserving relative paths and bundled resources. The optional `agents/openai.yaml` files supply discovery metadata. Install the four development skills together for the full workflow. Include `skill-debug` for the shared storage procedure and tracking. Use `skill-debug-evaluate` in this collection when studying authorized records. The root guides and synthetic exercises under `evaluations/` are maintainer resources.

### Installation Provenance

Every installation or update records the source repository, full resolved Git commit hash, and installed skill paths in a discoverable installation record. A branch or tag alone is insufficient because its target can change. Keep the record with the installed collection or in the project's established dependency records; include its location in the installation report.

Verify that the copied skill contents match the recorded revision. If installing modified working files, record the base commit, mark the installation as locally modified, and retain content fingerprints or the patch needed to identify the installed variant. When a source cannot be traced to a commit, report that limitation and preserve content fingerprints rather than inventing a revision. Updates replace the current installation identity while retaining earlier identities wherever evidence or dependency history refers to them.

These requirements apply to whoever performs installation, including an agent or external installer. They do not require a particular installation tool. Installation supplies instructions and resources; evidence collection uses the mechanisms established with the project.

## Models as Communication

A model is a purposeful representation of some aspect of a problem or solution. It selects the concepts, relationships, rules, and details needed to communicate an understanding. Its usefulness depends on what it needs to communicate and how it will be used.

Models can communicate in several directions:

* Up the conceptual hierarchy, connecting particular behaviors and implementation discoveries to broader purposes and constraints.
* Down toward code, giving concepts and decisions increasingly precise forms through rules, types, interfaces, tests, and implementations.
* Laterally across domains, providing common ground between different vocabularies, concerns, and ways of understanding a problem.

These directions inform each other. Implementation can expose an incomplete concept; another domain's perspective can reveal a missing constraint. Developing a model includes bringing those discoveries back into the understanding it represents.

Different purposes may call for different representations: a short explanation, a diagram, a vocabulary, a state machine, or executable code. Each should make its scope and assumptions clear. Connections between representations should let us follow a decision from its purpose to its consequences.

A useful model helps us ask better questions, expose disagreements, explain behavior, and reason about changes. Developing it includes comparing understandings through revisable sketches, examples, or other representations with the people who need to use it. Concrete situations help discover the concepts; the resulting explanation introduces the concepts needed to understand the detail. The model should remain useful between conversations and as implementation develops.

Code is also a representation of the model. Its ownership, interfaces, state, and control flow should let a maintainer follow the relevant meaning without reconstructing the implementation conversation. A first working structure can expose a better model or a simpler boundary; deliberate refinement connects those discoveries back to the application. Planning checks whether a model can support the intended work in practice and can redirect into model revision before committing dependent implementation.

## A Foundation for Modeling

A strong modeler needs a repertoire of established practices and the judgment to apply them. Context affects which practices fit, but we can begin with defensible defaults and explain the reasons for them.

The modeling baseline uses these practices:

* Use consistent domain language and clarify terms whose meanings differ across contexts.
* Make important states, transitions, constraints, and rules explicit.
* Establish clear responsibilities and boundaries so we can locate decisions and understand their effects.
* Encapsulate implementation details behind interfaces that communicate what a part does and what its use requires.
* Separate core decisions from external effects where doing so makes behavior easier to understand and verify.
* Use concrete examples and appropriate checks to connect intended behavior to implemented behavior.

Each practice should come with its rationale, conditions of use, costs, and reasons to reconsider it. More specific patterns and architectures should follow from the problem, its constraints, and the intended communication. The modeler should be able to explain that choice.

## Working Method

The collection draws on Abby Covert's *How to Make Sense of Any Mess*: identify the mess, state the intent, face reality, choose a direction, measure the distance, play with structure, and prepare to adjust.

Applied here, that means making the confusion visible, deciding what improvement would mean, examining existing conditions, and developing an understanding together. Concrete situations and provisional representations make assumptions and differences discussable. Comparing alternatives and exercising their promises supplies feedback that can refine the intention, model, plan, or implementation. These activities can overlap and recur.

The next activity, its precision, and its duration depend on the consequences of unresolved uncertainty and the commitment being prepared. A discussion can test meaning; a reader task can test an explanation; an experiment or working implementation can test feasibility and behavior. We establish what feedback would support continuing or redirecting the work, preserving flexibility where early detail would constrain an uncertain solution. Sufficient understanding for a bounded step allows work to proceed and produce further evidence.

## Improving Through Experiments

Experimentation should improve both the software being developed and the skills used to develop it. These are separate questions: a successful implementation provides evidence about that result; evaluating a skill requires examining how the method contributed.

Ordinary use in other projects can provide evidence for later study and skill improvement. Collection uses the selected local tracking level and available observations. Sharing requires separate permission. Studying that evidence can reveal questions for focused experiments without requiring everyday project work to become a process-improvement exercise.

Personal session analytics, project or organization reporting, and skill evaluation can have independent purposes and arrangements. The project setting governs local skill tracking. The records available depend on the host and the authorized source. Evidence retained for analysis need not become the agent's working context.

Clear failures can justify proportionate instruction changes while the method is exploratory. Adoption of a correction and evidence that it improves outcomes are separate judgments. For a focused comparison of a proposed improvement:

1. Describe the difficulty and the change we expect to see.
2. Preserve the current method as a baseline and choose a task that can reveal the difference.
3. Define a coherent candidate change and compare results under comparable starting conditions. A revision spanning several skills is evaluated as that method; isolating one contribution requires a comparison designed for it.
4. Examine correctness, clarity, effort, and unintended consequences. Use observations and feedback alongside measurements where appropriate.
5. Record what happened, the limits of the evidence, and whether to retain, revise, or reject the change.

For modeling, useful evidence includes whether a representation communicates its intended meaning, supports a decision, exposes an overlooked assumption, or helps carry a change correctly into code. Reading and change tasks can examine whether a maintainer can find a rule, explain a failure, or extend a responsibility coherently. The effort of creating and maintaining the representation also matters.

Focused studies define their experimental unit, measurement sources and scales, treatment of missing or unsuccessful work, comparison conditions, and stopping rule before interpreting results. Responses inside one run are not independent replications. The bundled [study guide](skills/skill-debug-evaluate/references/designing-a-study.md) develops these choices and their analysis limits.

Evidence from one task can support a specific correction. Claims that a method reliably improves outcomes need comparisons across relevant tasks and repetition when variability could affect the conclusion. Keep the effort proportionate to the uncertainty and consequences of the decision.

## Reading List

* Abby Covert. *[How to Make Sense of Any Mess](https://www.howtomakesenseofanymess.com/).* 2014.
* David Thomas and Andrew Hunt. [*The Pragmatic Programmer: Your Journey to Mastery*](https://www.informit.com/store/pragmatic-programmer-your-journey-to-mastery-20th-anniversary-9780135957059). 2nd ed., 20th Anniversary Edition. Addison-Wesley Professional, 2019.
* John Ousterhout. [*A Philosophy of Software Design*](https://web.stanford.edu/~ouster/cgi-bin/book.php). 2nd ed. Yaknyam Press, 2021.
* Claes Wohlin et al. [*Experimentation in Software Engineering*](https://link.springer.com/book/10.1007/978-3-662-69306-3). 2nd ed. Springer, 2024.
* NIST/SEMATECH. [*Engineering Statistics Handbook*](https://www.itl.nist.gov/div898/handbook/). Practical references for measurement, experimental design, and analysis.
