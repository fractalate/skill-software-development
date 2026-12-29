---
name: release-change
description: "Prepare and carry a change into its intended use with appropriate readiness checks, observation, and recovery. Use when a change must be deployed, published, distributed, or handed over for use."
---

# Release Change

Connect a prepared change to successful use in its intended context. Tailor the transition to the actual target, consequences, and authorization already established for the task.

## Model the Transition

Identify the exact artifact or revision, intended destination, current state, consumers, and evidence of readiness. Inspect available project procedures and tools. Where arrangements are missing, develop a transition suited to the project with the user. Resolve ambiguity about the artifact or target before an external mutation.

Model what changes during the transition: dependencies, compatibility, persistent state, configuration, access, and responsibilities. Connect the artifact's local checks to the behavior expected in use. Identify which assumptions can only be checked in the target context.

## Prepare Evidence and Recovery

Choose checks that can reveal a failed transition and observations that can establish the intended result. Use a rehearsal, limited exposure, or staged transition when it can resolve consequential uncertainty at reasonable cost. Define conditions for continuing, stopping, or recovering.

Establish how to recover the service or outcome if the transition fails. Account for state changes that cannot be undone by restoring an older artifact. Identify the relevant recovery mechanism and its limits before depending on it.

Complete the local and reversible preparation needed to make the action reviewable. Use existing authorization when it covers the specific action. When required authorization is missing, present the prepared action and its material consequences before requesting it. Preparation alone does not authorize publication or deployment.

## Transition and Observe

Carry out the authorized action using the established workflow. Verify which artifact reached which destination and observe the relevant behavior. If an operation times out or partially succeeds, inspect the resulting state before retrying; retries must account for effects already applied.

Use the predetermined observations to continue, stop, or recover. Distinguish an operation accepted by a tool from a change available to its consumers, and distinguish availability from evidence of the intended outcome.

Deliver the artifact and destination, actual transition status, verification evidence, recovery actions taken, and remaining observations or responsibilities. Use the project's agreed status and evidence mechanisms, preserving useful operational results where available. Suggest missing arrangements with the user. A handoff should leave its recipient able to use or operate the result with the necessary context.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect this skill's name and known version or content fingerprint to the released artifact and observed transition. Preserve failed or partial transitions and later operational feedback without relabeling them as successful releases.
