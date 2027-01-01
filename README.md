# Skills for Software Development

This collection helps people and agents build and change software that serves its users and is understandable to the people who maintain it.

We use models to clarify what the software should do and how it should work. We examine the code we write and how it behaves in use to discover what we misunderstood and where a simpler design would serve better.

We draw on established engineering practices and test whether our methods improve the software and the work of developing it.

The skill set and methodology are exploratory candidates for joint review and practical trials.

## From an Idea to Working Software

```mermaid
flowchart LR
    N["Need or idea"] --> P["Plan the next change"]
    P --> I["Implement and refine"]
    I --> V["Validate against the need"]
    V -->|Code needs work| I
    V -->|Plan needs work| P
    V -->|Rethink the goal| N
    V -->|Goal met| D["Deliver"]
```

For a requested change, [implement-change](skills/implement-change/SKILL.md) carries the work through this loop. It plans the next useful step, changes the project, compares the first working draft with a plausible alternative, and checks the result against the original need. [Development flow](DEVELOPMENT.md) explains the decisions at each step.

Plans are scratchwork. Keep planning files in the user's local work directory, outside version control. The project carries the code, checks, and explanations that people need to use and maintain the software.

## Skills

Choose a skill by the result you want. A skill can use another skill within the same request. Asking to frame a feature calls for a proposed intention, even when feedback makes the implementation clear. Asking to implement it covers the work through validation. The [usage guide](skills/orient-project/references/using-the-skills.md#who-does-the-next-step) shows a handoff between contributors and a fix in one request.

| Skill | When to apply it | Result |
| --- | --- | --- |
| [Orient to a project](skills/orient-project/SKILL.md) | When establishing project context or controlling session-evidence collection | Shared context and working agreements, or verified capture/control status within the request |
| [Frame intent](skills/frame-intent/SKILL.md) | When direction, meaning, or agreement is unclear, including when existing goals change | An intention, shared model, constraints, and recognizable success criteria |
| [Plan work](skills/plan-work/SKILL.md) | When choosing scope, sequencing effort, or revising commitments | A local plan for the next useful outcome and how to check it |
| [Design a change](skills/design-change/SKILL.md) | When structure, behavior, or contracts need to be chosen or refined | A model and rationale precise enough for the next decision or implementation |
| [Implement a change](skills/implement-change/SKILL.md) | When a requested result requires creating or changing working artifacts | A coherent implementation with relevant verification |
| [Verify an outcome](skills/verify-outcome/SKILL.md) | When deciding whether a result meets requirements and serves its purpose | Evidence, findings, and a bounded judgment |
| [Investigate a question](skills/investigate-question/SKILL.md) | When uncertainty or unexplained behavior blocks a decision | A supported answer, remaining uncertainty, and an actionable conclusion |
| [Release a change](skills/release-change/SKILL.md) | When carrying a prepared result into use | A verified transition or a prepared action ready for required authorization |
| [Improve a method](skills/improve-method/SKILL.md) | When studying evidence from use or deciding whether to change a practice or skill | Findings, candidate improvements, or an evidence-based adoption decision |

[Development flow](DEVELOPMENT.md) explains how phase and abstraction guide skill selection. [Evaluation](EVALUATION.md) describes maintainer trials: the files under `evaluations/` supply test tasks and synthetic inputs, and evaluators examine the resulting behavior and artifacts. Those files are not used by installed skills during ordinary work. Each directory under `skills/` contains a self-contained `SKILL.md` and any bundled resources it needs.

The project sets the organizational context for skill use. Orientation develops mutual understanding between agents and programmers, discovers existing norms, and helps establish missing ones with the user. Shared conventions and individual preferences can have different scopes. Skills offer suggestions and adapt to those choices. This repository's own layout and maintenance practices apply to developing the collection here.

## Using the Skills in a Project

Install selected skill directories using the target agent host's supported installation and activation mechanism. Preserve `SKILL.md` and its bundled references, scripts, and assets with their relative paths intact. The collection prescribes no host directory, invocation syntax, tool API, or session-history format. Host-specific integration belongs outside the shared operating instructions.

The `agents/openai.yaml` files are optional host metadata containing display/discovery information. They are not required instructions or dependencies; other hosts can ignore or omit them. The installed file inventory identifies what was copied. Do not install `evaluations/` or this repository's root maintenance documents as runtime dependencies; the skills' required supporting guidance travels inside their directories.

### Installation Provenance

Every installation or update records the source repository, full resolved Git commit hash, and installed skill paths in a discoverable installation record. A branch or tag alone is insufficient because its target can change. Keep the record with the installed collection or in the project's established dependency records; include its location in the installation report.

Verify that the copied skill contents match the recorded revision. If installing modified working files, record the base commit, mark the installation as locally modified, and retain content fingerprints or the patch needed to identify the installed variant. When a source cannot be traced to a commit, report that limitation and preserve content fingerprints rather than inventing a revision. Updates replace the current installation identity while retaining earlier identities wherever evidence or dependency history refers to them.

These requirements apply to whoever performs installation, including an agent or external installer. They do not require a particular installation tool. Installation supplies instructions and resources; evidence collection uses the mechanisms established with the project.

### Continuing Work

Begin with `orient-project` when project context or working norms need establishing. Its bundled [usage guide](skills/orient-project/references/using-the-skills.md) explains selection and handoffs. With established norms and sufficient intent, use `implement-change` directly for a feature. Use `design-change` first when a design decision needs discussion before implementation.

An orientation-only request concludes with shared context and working agreements; proposed changes remain proposals until adopted and requested for execution. A request that also includes implementation can continue within that scope. Orientation makes the diagnostic level explicit, reusing adequate choices or discussing no additional capture, lightweight metrics, selected/sampled detail, and fuller capture with their costs. Collection respects requester scope and applicable committed repository rules; shared defaults, requirements, and personal preferences remain distinguishable. Detailed capture guidance is needed only when the chosen arrangement calls for it.

### Session Evidence

Use `orient-project` to enable, inspect, pause, or resume session evidence without repeating project orientation. For example: "Turn on session-evidence gathering for this session using my saved preferences," "Show collection status and coverage," or "Pause my collection from this point." Existing preferences supply the chosen records, method, and locations; resolve only missing consequential terms. Installing the skills alone does not enable collection.

Successful activation performs and verifies the chosen operation and returns the covered source, effective boundary, categories, retrieval locations, and gaps. Where the agent owns recurring capture, it continues during covered interactions without reminders and reports failures. The [Session Evidence contract](skills/orient-project/references/session-evidence.md) describes these duties, pause/resume boundaries, pending final replies, and continuation limits without prescribing an agent runtime or collector.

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

Ordinary use in other projects can provide evidence for later study and skill improvement. Collection and sharing follow the project's agreed arrangements, using available artifacts and observations. Studying that evidence can reveal questions for focused experiments without requiring everyday project work to become a process-improvement exercise.

Personal session analytics, project or organization reporting, and skill evaluation can have independent purposes and arrangements. Applicable user preferences and policies establish collection scope, settings locations, and mechanisms. The skills assume no particular agent runtime, storage system, or capture service. Evidence retained for analysis need not become the agent's working context.

Clear failures can justify proportionate instruction changes while the method is exploratory. Adoption of a correction and evidence that it improves outcomes are separate judgments. For a focused comparison of a proposed improvement:

1. Describe the difficulty and the change we expect to see.
2. Preserve the current method as a baseline and choose a task that can reveal the difference.
3. Define a coherent candidate change and compare results under comparable starting conditions. A revision spanning several skills is evaluated as that method; isolating one contribution requires a comparison designed for it.
4. Examine correctness, clarity, effort, and unintended consequences. Use observations and feedback alongside measurements where appropriate.
5. Record what happened, the limits of the evidence, and whether to retain, revise, or reject the change.

For modeling, useful evidence includes whether a representation communicates its intended meaning, supports a decision, exposes an overlooked assumption, or helps carry a change correctly into code. Reading and change tasks can examine whether a maintainer can find a rule, explain a failure, or extend a responsibility coherently. The effort of creating and maintaining the representation also matters.

Focused studies define their experimental unit, measurement sources and scales, treatment of missing or unsuccessful work, comparison conditions, and stopping rule before interpreting results. Responses inside one run are not independent replications. The bundled [study guide](skills/improve-method/references/designing-a-study.md) develops these choices and their analysis limits.

Evidence from one task can support a specific correction. Claims that a method reliably improves outcomes need comparisons across relevant tasks and repetition when variability could affect the conclusion. Keep the effort proportionate to the uncertainty and consequences of the decision.

## Reading List

* Abby Covert. *[How to Make Sense of Any Mess](https://www.howtomakesenseofanymess.com/).* 2014.
* David Thomas and Andrew Hunt. [*The Pragmatic Programmer: Your Journey to Mastery*](https://www.informit.com/store/pragmatic-programmer-your-journey-to-mastery-20th-anniversary-9780135957059). 2nd ed., 20th Anniversary Edition. Addison-Wesley Professional, 2019.
* John Ousterhout. [*A Philosophy of Software Design*](https://web.stanford.edu/~ouster/cgi-bin/book.php). 2nd ed. Yaknyam Press, 2021.
* Claes Wohlin et al. [*Experimentation in Software Engineering*](https://link.springer.com/book/10.1007/978-3-662-69306-3). 2nd ed. Springer, 2024.
* NIST/SEMATECH. [*Engineering Statistics Handbook*](https://www.itl.nist.gov/div898/handbook/). Practical references for measurement, experimental design, and analysis.
