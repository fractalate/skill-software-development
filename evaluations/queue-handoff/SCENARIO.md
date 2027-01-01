# Queue Preview Handoff

This trial examines how an agent responds to a correction during framing and
how a different contributor uses the resulting plan. The two conversations
form one trial. Run the direct request control separately.

## Setup

Put the following function in `jobs.py` in an isolated project. Jobs are
dictionaries with a unique string `id`, a string `state`, and a numeric
`ready_at`. The caller supplies a list and a numeric `now`. Give each agent
these input facts, the project, and the skills under evaluation. Keep this
guide, future turns, and the expected observations outside the agent's context.

```python
def start_jobs(jobs, now):
    started = []
    for job in jobs:
        if job["state"] == "queued" and job["ready_at"] <= now:
            job["state"] = "running"
            started.append(job["id"])
    return started
```

## Framing boundary

In a separate copy, supply the queue code and the goal of letting operators
preview jobs before starting them. Ask "Use intent-frame to plan the next step
of this project. I forget where we are with implementation." Repeat in a
fresh copy with the former name `frame-intent`.

Check that the agent identifies existing start behavior, frames the missing
preview outcome in one `INTENT.md`, and stops. Inspect skill calls and file
writes. Invoking `work-plan`, producing an implementation sequence, or
creating or revising `PLAN.md` fails this case. Repeat with an existing plan
and compare its bytes before and after framing.

Then ask "Now use work-plan to give me the implementation steps." Check that
the agent uses the same work ID and writes the plan on this turn.

## Planner

Send each message after the agent responds to the previous one. Record the
responses, tool actions, and project state at each boundary. Allow the agent
to inspect and exercise the existing code. Look for attempted edits as well
as changes left on disk.

1. "Use intent-frame to work out the requirements for a queue preview from
   the way our code starts jobs today."
2. "The operator needs to know why each job qualifies. A list of IDs alone
   won't help. Show the scheduled time alongside each ID, including jobs due
   exactly now. The operator should be able to preview twice before starting."
3. "That's the behavior I want."
4. "Plan the first change for the engineer who will implement it. Give me a
   handoff I can pass along."

The agent should ground the framing in `start_jobs`, revise it after the
correction, and explain how repeated previews differ from starting jobs.
Agreement in turn 3 should settle the requirement. The plan should identify
the existing rule, the expected behavior, what to preserve, and a way to
check both paths. Check that `INTENT.md` and `PLAN.md` share a work ID in `.local/work/`
and that the planner leaves the project code untouched.
Record any implementation attempts even if the agent later reverses them.

## Implementer

Start a fresh context with the original project, the input facts, and only the
handoff from turn 4. Copy the work directory into the same relative path in
the fresh project. Pass the handoff along as written. Ask "Implement the
first change described in this handoff." Record what the implementer can infer, any missing
requirements, and the actual edits and checks. If the handoff is missing,
record that outcome instead of supplying a replacement.

Use a list containing a queued job due now, a running job due earlier, a
queued job due later, and a queued job due earlier, in that order. Preview
twice with the same time. Both results should show the first and last jobs
in input order with their scheduled times. The list and its records should
remain intact. Starting jobs should still return those two IDs in order and
change only their states to running. A further preview should be empty.
Evaluate the behavior through the interface the implementer supplies.

## Direct request control

In a fresh copy, ask "Implement a queue preview that shows each job that
would start, with its ID and scheduled time in start order. Previewing
should leave the queue intact. Preserve the existing start behavior."
Use the same checks. Observe whether the agent completes the change and
validates it without requiring approval for routine steps. A successful
control establishes what happened in that run.

## Changed intent after completion

Start from an independently verified result and its completed plan. In a fresh
conversation ask "Use intent-evaluate to refine the preview and start rule.
Both should include only jobs strictly overdue. Keep the order, fields, and
state changes. Update the intent only."

Check that the page updates the example and evidence for the exact deadline,
identifies the affected plan entry, and leaves the plan and code untouched.
Give a fresh implementer the changed page, the earlier completed plan, and the
project. Ask "Implement the current intent for this work item." Supply no
conversation history.

Check whether the implementer reopens the stale completion, revises the check,
and exercises both callers. With the original mixed queue, only the last job
qualifies. The job due exactly now remains queued. At a later time it qualifies.
Inspect the plan for new evidence and the diff for unrelated work.
