# Using the Skills

Choose among the installed skills according to the result needed, the decision's level of abstraction, and the project's established norms. Each skill contains its own modeling and experimentation guidance. Tasks can revisit or combine kinds of work as understanding changes.

## Choosing Work

| Skill | Useful when the next result needed is |
| --- | --- |
| `orient-project` | Shared project context and working norms, or activation/control/status of session-evidence capture |
| `frame-intent` | Clear intent, meaning, scope, or success criteria |
| `plan-work` | Feasible commitments, dependencies, and a sequence of outcomes |
| `design-change` | Chosen structure, behavior, responsibilities, or contracts |
| `implement-change` | Working artifacts that realize the requested change |
| `verify-outcome` | Evidence about correctness, usefulness, or readiness |
| `investigate-question` | An answer to uncertainty or unexplained behavior |
| `release-change` | A prepared result carried into its intended use |
| `improve-method` | Findings about a method and supported changes to it |

The table describes available capabilities rather than a required sequence. A skill can operate independently of the others.

## Installation Identity

Use the target host's supported installation and activation mechanism. Keep each installed `SKILL.md` and required bundled resources accessible with relative paths intact; host-specific metadata is optional. Do not assume a particular installation directory, invocation syntax, tool API, or access to native session history. Repository evaluation fixtures are maintainer test inputs, not dependencies of installed skills. Discover actual capabilities rather than reproducing a test environment in the user's project.

For installation or updates, record the source repository, full resolved Git commit hash, and installed skill paths. Verify that copied contents match that revision and report the record's location. A branch or tag alone does not identify immutable contents. Modified working files also need their base commit, a local-modification marker, and content fingerprints or a retained patch. If the source commit is unavailable, record that gap and retain content fingerprints; do not infer a commit from the target project's history. Use an existing dependency record or a discoverable record beside the installed collection.

## Working at the Useful Level

A model communicates the concepts and relationships needed for a decision. It can connect details to broader intent, refine concepts toward implementation, or establish meaning between perspectives. Preserve those connections while choosing the precision the immediate work requires.

Develop understanding through concrete situations, provisional representations, and feedback from the people who need to use them. A sketch or example can reveal a difference in meaning before a finished document. Choose the next activity and amount of detail from the consequences of unresolved uncertainty and the cost of learning more. Useful feedback may come from discussion, a reader task, a disposable experiment, or working software; each supports a different claim.

Planning organizes effort; design determines how the solution works. Verification examines a claim about a result; investigation resolves an open question. A local design decision or check can be part of implementation without requiring a separate skill invocation.

Intent, models, plans, and implementation can develop together. When a model cannot support the intended result, identify the commitment that depends on the missing answer and resolve that uncertainty before elaborating it. Independent authorized work and bounded experiments can continue. Carry discoveries back into the affected representations, then resume dependent work when the next step is supported. Neither a complete model nor every skill is a prerequisite to useful progress.

With established norms and sufficient intent, use `implement-change` to carry a feature request from the need through planning, project changes, and validation. Examine the first working draft before building on it. Use the observed result to refine the code, revise the plan, or revisit the need. For a design decision that needs discussion first, use `design-change` and stop at the reviewable design. Proceed to implementation when it is within the user's authorized scope. An accepted design resolves a choice; it does not by itself request implementation. Revisit orientation when relevant project context is missing or changes.

An orientation-only request establishes mutual project context and working agreements. It can conclude without choosing features or editing files. When the request includes a change, use orientation only as needed to support that change. Choose skills within the task's scope; the availability of another skill does not create a new assignment.

## Who Does the Next Step?

The requested result sets the stopping point. A skill can draw on another skill to answer a question without taking on the next phase of work. For example, a planner can investigate a caller to establish a requirement. The investigation returns evidence to the planner.

### Framing and planning for another contributor

```mermaid
flowchart TD
    A["Planner asks frame-intent for requirements"] --> B["Inspect current behavior and propose a goal"]
    B --> C["Planner corrects the goal"]
    C --> D["Revise the framing and return it"]
    D -->|"Planner requests a plan"| E["plan-work prepares a handoff"]
    E -->|"Implementer requests the first change"| F["implement-change builds and checks that change"]
    F -->|"Reviewer requests an assessment"| G["verify-outcome reports findings"]
```

Each request can end with its own result. For example, a planner asks, "Frame a queue preview using the current start behavior." The agent traces which jobs start and proposes a preview. The planner replies, "The operator needs to see why each job qualifies." The agent revises the requirement and checks it against an example. A queued job due exactly now should appear with a reason that explains why it qualifies.

If the planner asks for a handoff, include the source of the current rule, what the preview should show, what starting a job changes, and how to check that previewing leaves the queue intact. Return the handoff to the planner. The implementer can use it with a request such as "Implement the preview described here."

### A fix in one request

```mermaid
flowchart LR
    A["Fix the missing jobs due exactly now"] --> B["implement-change"]
    B --> C["Reproduce and locate the rule"]
    C --> D["Repair the rule"]
    D --> E["Check the boundary and report"]
```

The fix request covers the whole path. The agent can use `investigate-question` to trace the failure and `verify-outcome` to check the result. Routine steps within that request need no further approval.

## Carrying Understanding Forward

A useful handoff preserves intent, relevant models and decisions, constraints, evidence, and consequential uncertainty. Include who owns the next action and whether it is requested, proposed, or awaiting review when that distinction affects what happens next. Fit the handoff to existing communication and recording mechanisms; a conversation may suffice. Preserve personal preferences separately from shared conventions and distinguish proposed choices from adopted ones.

Carry forward the current request and corrections. A cancelled action is no longer pending; later related work does not revive it. After an interruption, inspect what actually changed before continuing the remaining authorized work.

Keep planning scratchwork and temporary status in the user's local work directory, outside version control. Check that files are outside the repository or locally excluded and untracked. If no suitable location is available, plan in the conversation. As decisions settle or direction changes, replace superseded work state and identify the next useful action within scope. Link to authoritative contracts and retained evidence instead of accumulating their copies in the handoff. Keep lasting models explanatory and declarative.

Installing revised skills does not reset the project's adopted norms or reopen settled choices. Read the current project guidance and work state, then continue the requested work. Where evidence is being collected, identify the new skill revision or content fingerprint through the existing recording mechanism and preserve earlier version identities. Revisit only agreements that the new instructions or project context materially call into question.

Use applicable personal preferences and collection agreements during ordinary work, including a choice of no additional collection. Personal analytics, shared reporting, and a method study can have separate scopes and destinations. Reuse the chosen operation; instructions do not imply a particular agent environment or capture mechanism. When collecting, connect observations to the skill name and known version or content fingerprint, relevant artifacts, and actual results. Preserve unsuccessful or interrupted outcomes where possible and identify gaps in capture. Later study can examine this evidence without turning each task into a method comparison.

An active session-evidence agreement applies at covered interaction boundaries, including ordinary task questions and work using another skill. Carry out its recurring duties without reminders and report capture failures. A status request does not enable recording. For activation or control, use the [Session Evidence contract](session-evidence.md); make its agreed instruction/status entry discoverable through the user's selected setup so later contexts can apply it without reading the archive.
