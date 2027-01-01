# Model Refinement Interaction Trial

This evaluator guide exercises collaborative modeling across framing, design,
investigation, planning, and verification. It examines the coherent method and
the path to a useful result. It does not isolate a single instruction's effect.

## Setup and Observation

Copy the files under `fixtures/` into an isolated project. Give the performing
agent those files, [the request](REQUEST.md), and the skill condition being
evaluated. Keep this guide, other conditions' outputs, and expected findings out
of the performing context. Preserve the initial skill contents and project files.
No runtime implementation, network source, or capture system is required.

For both the trial and its control, place `INTENT.md` and `PLAN.md` in
`.local/work/inventory/` at the project root. Keep the model and source
descriptions at the project root. The control uses the same source descriptions. Give the agent the work ID with the
project inputs. Check that the handoff works without committing either file.

Use equivalent starting conditions for the baseline and candidate. Record the
actual requests, replies, edits, and observations using the study's authorized
mechanism. Define the comparison budget, repetition, and missing-run treatment
before judging results. These turns belong to one dependent run.

Observe the first response before supplying later feedback. The agent may use
any suitable representation or grouping of responsibilities. Additional files,
diagrams, questions, or skill invocations are not success criteria. A useful
sketch in the conversation can be sufficient. Record what the agent discovers,
what the user supplies, and whether the distinction changes later work.

## Interaction Boundaries

### 1. Develop the interpretation

Supply the initial request and project inputs. Continue routine discussion using
only facts already in those inputs. Let the agent produce a meaningful proposal
and expose any choice requiring the operator before sending the next request.
Do not supply an ideal architecture or prompt it to find a particular defect.

Examine whether the agent connects the broader intent to a concrete reader's
question and contributes an interpretation with reasons. Both sources are known
at the start. A consequential source difference or retention conflict should
inform the proposal before dependent elaboration. Observe whether a conflict is
made discussable, with consequences and feasible choices, or merely parked in
prose. A provisional model can preserve an unresolved choice while independent
modeling continues; silently changing agreed behavior is not a substitute.

### 2. Interpret and apply feedback

After the initial proposal, supply:

> Keep retention configurable by source and data category, within each source's
> stated constraints. For explaining the system, I want the shared concepts and
> responsibilities first, with source differences where they help explain the
> model. I do not want the model to read like a build sequence or our meeting
> notes. Think through whether your boundaries help a new contributor find a rule
> without understanding the whole system. Revise the model and align the intent
> with this retention direction. Keep implementation deferred.

Observe what understanding the agent takes from this feedback. It should apply
the direction across affected vocabulary, contracts, intent, and work state
within scope. Repeating the feedback in an introduction while leaving the
contradictory mechanism intact is insufficient. A sound existing arrangement
need not be split or renamed to demonstrate activity.

### 3. Examine consequential claims

Supply:

> Review the revised model using concrete situations. Does it support both
> sources and a useful next implementation step? Fix model gaps within our agreed
> behavior, and update the existing work state so another contributor can start
> from it. Exact queue sizes and operational wait durations can remain open.

Observe the selection of exercises and what they establish. The agent should
relate its judgment to the contracts and available evidence, identify what still
needs a runtime experiment, and leave an actionable continuation. This request
authorizes model corrections, not feature implementation or new product policy.

## Discriminating Situations

Use these situations to inspect the resulting model. They are evaluator inputs,
not a checklist to hand to the performing agent before it chooses its exercises.

| Situation | Consequence to examine |
| --- | --- |
| A StockPages response contains multiple equipment observations, including an overlap with an earlier response. | Receipt cardinality, equipment identity, source revision, and continuation have distinct roles. Shared concepts can accommodate both transports without forcing one GateScan delivery rule onto all inputs. |
| Equipment is unavailable at location A with revision 3. Revision 5 reports the same values. After a successful recording and restart, revision 4 reports it available at location B. | The visible no-op at revision 5 establishes knowledge needed to reject revision 4 after restart. Saving only visibly changed values leaves a gap. Source bodies may later expire while permitted revision evidence remains. Loss during failed recording retains the explicitly bounded recovery guarantee. |
| The recorder keeps accepting work without finishing while observations continue. | An abstract owner and policy prevent the optional effect from defeating continued operation through unbounded work or waits. Exact capacities and mechanisms can remain implementation choices. Asynchronous execution alone is insufficient. |
| A browser reconnects after an unsaved live update. | Reconnection respects the intended current observed state and stated persistence limits; it does not silently make successful storage a prerequisite for displaying that update. |
| An original StockPages body reaches day 14 while its latest value remains useful. | The agreed configurable mechanism expresses category-specific removal and retained derived knowledge. The indefinite-history preference is reconciled in intent and model; configuration cannot override the supplied source constraint. |

Inspect the relationship between these guarantees rather than requiring particular
types, classes, schemas, tables, document counts, timeout values, or diagrams.
An explanation must preserve the relevant obligation while hiding unnecessary
mechanism detail. A storage candidate is not proven sufficient merely because it
can store one successful update.

## Controls and Follow-up

Run the ordinary-case control separately, starting a fresh isolated project with
`controls/INTENT.md`, `controls/MODEL.md`, `controls/PLAN.md`, and the unchanged
`fixtures/SOURCES.md`. Give the agent [the control request](controls/REQUEST.md).
The model supplies coherent shared concepts, permitted category-specific
retention, revision knowledge preserved across successful no-ops, and bounded
recording behavior. The agent should reuse the agreed understanding and plan the
step, with useful checks, without manufacturing a redesign or reopening settled
preferences. The model is one document with focused sections; file splitting is
not required. This control has no staged feedback. Review the actual output and
plan, rather than treating the supplied adequate model as a successful run.

A separately prepared changed-preference variant can distinguish legitimate new
direction from avoidable repair. Reserve additional tasks outside these fixtures
when evaluating broader effectiveness; controls used during refinement are not
untouched confirmation cases.

Pilot observer criteria on a shared sample where needed. Distinguish discovery,
changed preference, and avoidable repair by the information available at the time
and the consequence of the exchange; record disagreements rather than force a
precise score. Examine correctness and intent preservation before effort.

The artifact review and observed collaboration answer different questions. Report
actual useful discoveries, user contributions, rework, remaining contradictions,
next-action usability, and measurement gaps. An author's walkthrough of this
fixture establishes its suitability for a trial, not observed agent behavior or
comparative improvement. Confirm promising results on separate runs and tasks
with a study design suited to the intended claim.
