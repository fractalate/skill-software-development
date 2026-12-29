---
name: plan-work
description: "Organize work into achievable outcomes, dependencies, and evidence checkpoints. Use when effort must be scoped or sequenced, commitments need justification, or changing constraints require a revised plan."
---

# Plan Work

Produce a plan that connects intended outcomes to feasible commitments and learning. Choose the level of detail needed for the next decisions, and retain relevant constraints from the surrounding work.

## Model the Work

Establish the work's outcome, existing state, available resources, constraints, and decisions already made. Reuse adequate software intent while keeping this work's objective, priority, and completion conditions distinct from lasting product behavior. Surface gaps that would make sequencing or commitment unreliable.

Before a commitment depends on technology or environment, identify the target runtime/platform, relevant version and compatibility constraints, and established user or project preferences. Distinguish the intended target from the agent's current environment. A library or protocol does not establish an unstated language or runtime. Reuse adequate choices and resolve consequential gaps before dependent work; routine compatible choices can remain delegated. A decision may stay open when the next outcome does not depend on it, with an owner and decision point.

Represent the work through outcomes and dependencies. Each useful unit has a purpose, prerequisites, a recognizable result, and evidence that it is complete. Group work where it shares a decision or produces a coherent result. Expose dependencies on access, other people, external systems, and unresolved questions.

Distinguish dependency order from preference or calendar order. Choose boundaries that allow meaningful feedback and useful partial results. Where implementation is involved, consider thin paths through the system that can reveal integration problems early. Check how the first capability fits shared application entry points and resources without designing all future features. Keep uncertain estimates qualified and grounded in available evidence.

Explain why a proposed first outcome advances the user's current goal and which assumptions make it a useful foundation. Where another starting point could better serve a different priority, make that alternative discussable before narrowing to implementation details. A suggested foundation does not become a prerequisite merely because it was proposed first; a deferred example remains deferred.

## Check the Model's Fit

Before sequencing dependent implementation, walk a representative outcome and a consequential constraint through the existing application or feature model. Check whether its responsibilities, contracts, state, and resource assumptions can support the intended behavior in the target context. Distinguish a routine implementer-owned choice from a contradiction or missing concept that makes the proposed work impractical. Use a bounded probe when feasibility cannot be judged from available evidence; state the observation that would change the judgment.

When a mismatch invalidates the plan, make model revision the next outcome instead of planning around the contradiction. Explain what the current model cannot support, the evidence or unresolved assumption, and the smallest concepts or boundaries needing reconsideration. Propose the revision and its scope through the project's decision process. Revise the authoritative model when that work is authorized; otherwise deliver the blocking question and proposed revision work. A planning request does not silently authorize changing agreed behavior.

Resume planning from the revised model: recheck the affected dependencies, increment boundaries, and completion evidence. Preserve the intended outcome and identify any approved change to it. Model revision is part of the feedback path, not a required phase for every plan. An adequate model can support immediate planning.

## Plan for Learning

Find uncertainties that could invalidate the proposed sequence, cost, or direction. Place a bounded investigation before the commitment that depends on its answer. State what the investigation must establish and how its possible results change the plan. Check consequential access or authorization prerequisites early where possible; independent local work can continue while access remains unresolved.

Distinguish completing the feature from answering the next uncertain question. Keep the first learning checkpoint small enough to redirect cheaply, with evidence and a useful result where feasible. An integrated feature need not be the first checkpoint, and a prototype passing its checks does not establish feature completion.

Size an increment so its consequential decisions and result can be reviewed together. A path can be thin in code volume yet contain too many new contracts or failure policies for useful feedback. State its main learning question or outcome, stable boundaries, and completion evidence. Include examination and refinement of the first working structure before building substantially on it. Revise a growing unit rather than silently expanding the commitment; avoid fragmenting work into stubs that neither advance the goal nor resolve an uncertainty.

Set checkpoints around decisions and evidence. Include conditions for continuing, changing direction, reducing scope, or stopping. Account for integration, verification, and transition into use where they affect feasibility. A plan can revisit work and contain concurrent activities; adapt its shape to the project.

Check the plan against dependencies, resource limits, and a plausible adverse result. Confirm that the first unit can actually start and that its completion advances the intention. Seek confirmation of commitments involving others rather than inventing their availability or agreement.

## Deliver

Present the sequence or dependency model, the next actionable unit, significant assumptions, and evidence needed at decision points. Explain tradeoffs that affect the requested commitment. Use the project's planning, status, and evidence mechanisms. Where these are missing, propose a lightweight approach with the user. Follow the project's update and retention practices; the skill requires no particular tracker, document, or history format. Stop at the planning scope requested; implementation can proceed when it is also authorized.

For continuation across contexts, make the existing work record discoverable to its intended participant. Keep its active entry compact: objective, current outcome, unresolved choices, next action, constraints, and completion evidence. Replace superseded state and refer to authoritative contracts and retained evidence instead of accumulating competing copies or a second history. Follow agreed retention and custody; simplifying work state does not authorize deleting evidence or inventing transfer work. Check actual artifact/worktree state before describing a handoff. A fresh context should be able to start without reconstructing archived conversations or loading every model; this need not create a separate file.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect this skill's name and known version or content fingerprint to the plan, decisions, and observed feedback. Later changes to estimates or dependencies can then be related to the conditions under which the plan was made.
