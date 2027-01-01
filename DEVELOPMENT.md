# Development Flow

Use the project root for all relative paths. Read the project guidance and the current request before choosing a work item. The request determines where to stop. Each skill reads `.local/skill-debug.json` at entry and applies the selected tracking depth.

## Local work

Use `.local/work/<work-id>/` for each distinct outcome. Reuse the supplied ID or the unique match. For new work, choose an unused lowercase kebab-case ID such as `queue-preview`. If several items fit, resolve the ambiguity before editing. Use the same ID for follow-up requests and handoffs. Keep unrelated changes in separate directories.

Keep `.local/` untracked. In Git, verify the exclusion with `git check-ignore .local/work/queue-preview/INTENT.md` and check for existing tracked files with `git ls-files -- .local/`. If needed, add `/.local/` to the checkout's local exclude file. Keep the project code, tests, and maintained contracts in their normal locations.

## From intention to delivery

1. **Frame.** Write `INTENT.md` from the request and the actual situation. Use a representative case to clarify what matters. A direct implementation request can supply the whole intention.
2. **Evaluate.** Check the page when a reader could infer a different outcome, feedback changes the meaning, or the user asks for review. Compare predictions from the page with the user's purpose and actual constraints. Revise the page in place when authorized. Identify any affected plan entries. An evaluation alone leaves planning decisions to the next planning or implementation request.
3. **Plan.** Trace the intended behavior through the current code. Write `PLAN.md` with the smallest useful increment, its dependencies, and the check that would justify continuing. Make uncertain assumptions testable.
4. **Implement.** Follow the next increment through the real entry point. Compare the first working draft with a simpler expression of the rule. Verify the intended use and preserved behavior, then update the plan with observations. Repeat through the requested scope.

A failed check can reveal a local defect, an infeasible approach, or a mistaken interpretation. Repair the defect and repeat the check, revise the plan, or revisit the intent accordingly. Resolve consequential product choices with the user. Continue independent work within scope.

## A handoff by example

Keep the intention to a single Markdown page, using at most 350 words. Use the headings below and add `## Open decisions` only for unresolved choices. State what depends on each choice. Keep a stable link to any authoritative contract.

```markdown
# Preview jobs before starting them

## Purpose
An operator needs to see which jobs would start now and why.

## Behavior
At time 5, a queued job due at 5 appears with its ID and scheduled time.
A queued job due at 6 and a running job due at 3 are excluded.

## Boundaries
Preserve input order. Preview leaves every job intact. Starting jobs still
returns IDs and changes only the selected jobs to running.

## Evidence
Two previews at the same time return the same pairs. Starting returns
the corresponding IDs in order. A third preview returns an empty list.
```

Keep the active plan beside the intention. Use one `[next]` at most. Use `[pending]` for later work, `[blocked]` for an unmet prerequisite, and `[done]` with observed evidence for completed work. Add `## Decisions` when needed, with the owner, affected increment, evidence needed, and consequences of each choice.

```markdown
# Queue preview

## Outcome
[Intent](INTENT.md) -- Preview and start agree on eligibility and order.

## Fit
jobs.py selects queued jobs due at or before now inside start_jobs.
Share that selection rule and keep mutation with start_jobs.

## Increments
1. [next] Expose preview -- exercise the mixed queue in the intent twice,
   then start and preview again. Check the returned pairs, IDs and states.
```

Pass the work directory and relevant project state to the next contributor. On resumption, verify the starting conditions and completed checks against the current tree. Compare each planned result and check with the current intent, even for completed work. A fresh reader may have only the two documents and the code.

For example, suppose the operator changes the deadline from "due at or before now" to "due strictly before now" for both operations. The old example and checks at time 5 no longer establish the result. Update the intent's example and evidence together. On resumption, reopen the affected increment and check both operations at the boundary. Preserve the existing order and mutation rules. If only preview changes, the shared selection rule itself needs reconsideration.

## Foundations

These sources inform the model and its practices:

* Abby Covert's [*How to Make Sense of Any Mess*](https://www.howtomakesenseofanymess.com/) connects intention, shared language, representations, baselines, and adjustment. Objects that participants can examine together expose differences in mental models; scope and scale follow what people need to understand.
* SEBoK's [life cycle models](https://sebokwiki.org/wiki/Life_Cycle_Models) describe lifecycle processes that can be applied concurrently, iteratively, and recursively.
* IBM's [account of the Unified Process](https://www.redbooks.ibm.com/redbooks/pdfs/sg247362.pdf), chapter 2, distinguishes phases from recurring disciplines whose emphasis changes over time and adapts process formality to project needs.
* The SEI report on [spiral development](https://www.sei.cmu.edu/library/spiral-development-experience-principles-and-refinements-spiral-development-workshop-february-9-2000/), particularly its six invariants, uses risk to select the next activity, effort, precision, and evidence for commitment. Requirements, architecture, plans, and relevant code develop as a mutually feasible whole.
* John Ousterhout's [lecture on designing abstractions](https://web.stanford.edu/~ouster/CS349W/lectures/abstraction.html) examines information hiding, interface complexity, concrete experience, and the costs of unnecessary layers. His freely published [second-edition extract](https://web.stanford.edu/~ouster/cgi-bin/aposd2ndEdExtract.pdf), chapters 6 and 21, develops useful generality and the choice of what matters to a caller or reader.
* Andrew Hunt and David Thomas's [*The Art in Computer Programming*](https://media.pragprog.com/articles/other-published-articles/ArtInProgramming.pdf) discusses prototypes, thin working paths, and feedback for deciding when work is complete.
* The freely available [Pragmatic Paranoia sample](https://www.informit.com/articles/article.aspx?p=2982114), topics 23-27 from *The Pragmatic Programmer*, connects contracts, semantic invariants, resource ownership, and small steps with feedback. Its practices require interpretation at the boundary and failure policy being designed.
