# Development Flow and Skill Selection

## From a Need to a Validated Change

The [core process](README.md#from-an-idea-to-working-software) describes what `implement-change` does for a request to change the project. Each step answers a question that guides the next action.

1. **Need or idea.** Who needs to do what? Start with a concrete use and identify what should change for that person and what must still work. If a disputed meaning would change the result, resolve it before building on it.
2. **Plan.** What is the smallest useful result that can test the idea? Identify the affected path, the choice most likely to change the approach, and an observation that would support continuing. Use `plan-work` when the plan itself is the requested result or sequencing requires deeper work.
3. **Implement.** Make the change through the project's normal entry points. As soon as the path works, revisit a consequential choice using the actual code. Compare how a caller would use the draft and a simpler alternative, or how two established callers handle the same rule. Refine the draft where the comparison exposes a cost.
4. **Validate.** Try the original use and an important variation. Check the observed effect, preserved behavior, and what a maintainer must know to make a nearby change. Repair a local defect and repeat the affected checks. Replan when a dependency or assumption fails. Revisit the need when the result works as specified but fails to serve its user. Deliver when the requested outcome is supported by evidence.

For example, a user wants to resume an interrupted export. Plan a small export that stops midway and specify which records should appear after resumption. Implement the path and inspect what the caller must remember. If the caller has to reconstruct the last successful write, compare that interface with one that returns the resume position. Validate by interrupting a write and resuming through the normal entry point. A duplicate record calls for a fix. A sink that cannot identify successful writes calls for a new plan.

### Local planning work

Keep plans, exploratory notes, and active work entries in the user's local work directory. Reuse the agreed location and check that planning files are outside the repository or locally excluded and untracked. Keep them out of commits. If no location is available, plan in the conversation and establish a local location when continuity requires a file. A short change can use a one-sentence plan.

Keep the current objective, open decisions, next action, and completion evidence together. Replace superseded steps as the work develops. When the work ends, close the entry according to the user's retention arrangements. Carry lasting behavior, contracts, and rationale into the appropriate project artifacts through authorized implementation. A plan can point to those artifacts without duplicating them.

## A Model of the Work

Development connects intent, models, changes, and evidence through feedback. Intent describes a desired effect. Models make the relevant understanding communicable. Changes realize decisions in artifacts and their use. Evidence examines the connection between the result and the intention.

```mermaid
flowchart LR
    I[Intent] -->|guides| M[Models]
    M -->|inform| C[Changes]
    C -->|are examined through| E[Evidence]
    E -->|refines| M
    E -->|prompts reconsideration of| I
```

The arrows describe relationships that remain active as work progresses. A project can revisit them at different levels of abstraction.

A commitment allocates effort or makes a choice harder to reverse. Before a consequential commitment, examine the assumptions it depends on and the evidence needed to support it. Choose the next inquiry by the consequences of being wrong and the cost of further learning or delay. Precision can protect a critical boundary or prematurely constrain an uncertain solution. New evidence can change the model, the plan, or the intention itself.

Planning tests whether the existing model can support the proposed work under actual constraints. A contradiction can make model revision the next outcome: identify the mismatch and the commitment it blocks, then reconsider the affected concepts or contracts within the authorized scope. Independent work or a focused experiment can contribute evidence while that answer remains open. Recheck dependent work once the model supports the bounded next step. An unresolved model defect remains visible; implementation can discover a later contradiction and return work to this feedback path.

The project's lifecycle and working practices give activities their immediate purpose and emphasis. Activities can recur or proceed concurrently; their sequence depends on the project's dependencies, uncertainty, and constraints. Development continues as outcomes are observed in use and new needs emerge.

## Project Orientation

Orientation establishes mutual understanding between agents and programmers about a project's context and their collaboration. In an existing project, it discovers relevant organization, guidance, and information locations. In a new project, it helps establish useful norms with the user. Reuse an adequate orientation and revisit it when relevant circumstances change.

The project determines how work is coordinated and how models, status, experiments, and evidence are kept. Shared defaults and individual preferences have explicit scopes; instruction placement and data storage are separate choices. Skills can suggest compatible arrangements where needed. Orientation distinguishes understanding a practice, adopting a convention, and requesting its execution. It requires no particular project layout, tracker, record format, or lifecycle.

For an orientation-only request, shared context and working agreements are a complete result. Selecting a first product version or changing project artifacts belongs to work the user also requests. Orientation within an implementation request supplies necessary context and allows that authorized work to continue.

Evidence from normal use can later support study and improvements to the skills. Its detail, frequency, capture, retention, retrieval, and sharing follow the project's arrangements, including a choice of no additional collection. Developing the skills in this repository and using them in another project have separate organizational contexts.

## Abstraction and Communication

The useful level of abstraction is relative to the subject, audience, and decision. It determines which concepts and relationships are visible and which details can be hidden. There is no required inventory of levels.

Moving toward broader concerns asks what a detail means for the surrounding purpose. Moving toward greater precision asks how a concept is realized and what must remain true. Moving between perspectives asks which meanings and constraints must be shared. Keep the connections between these views clear enough to follow the consequences of a decision.

Model construction uses concrete situations and revisable representations to compare understandings with intended participants. Discover abstractions through particular needs, then explain the result through the concepts its readers need. Compare structures by the total knowledge they require across boundaries, including what can be understood independently and what changes together. Useful generality can simplify current work without speculative future facilities. More layers, diagrams, or smaller units do not by themselves reduce complexity.

Phase and abstraction both influence skill selection. A later discovery may require reframing intent; detailed work may require a new design decision. The skill must address the work needed now at the level where that work can be understood and acted on.

## Choosing and Combining Skills

Use the [skill catalog](README.md#skills) to identify the immediate result needed. Establish the subject and surrounding constraints, the intended communication, and the uncertainty that matters to the next commitment. Reuse adequate models and decisions already available.

Framing and planning establish direction and commitments. Design develops the structure, behavior, and contracts that a decision requires. Implementation realizes the change. Verification examines what the result establishes, and release carries a prepared result into use. Investigation can resolve a consequential question wherever it arises. Method improvement evaluates how the work is done.

The requested result determines where the agent stops. A skill can use another skill to answer a question within that request. Feedback can change the requirements while the assignment remains framing or planning. A request to implement a change covers the necessary planning, edits, and checks. The [sample flows](skills/orient-project/references/using-the-skills.md#who-does-the-next-step) illustrate both cases.

Planning organizes effort and commitments; design determines the structure and behavior of the solution. Verification assesses a claim about a result; investigation resolves a question that affects a decision. Each skill includes the local modeling and experimentation its task needs. Use another skill when its distinct result becomes useful.

A working draft supplies evidence for structural refinement. Follow an ordinary path and a consequential failure or plausible change to examine responsibility, state ownership, and what callers must understand. Revise the structure and reconnect discoveries to the model. This applies the collection's modeling and feedback practices to code without prescribing a style, architecture, or separate phase for every edit.

A handoff carries the intention, relevant model and decisions, constraints, and evidence needed by its next consumer. A planner can trace current behavior through the code and give another contributor the requirements, examples, and checks needed to implement a change. Identify who owns the next action and which choices remain open. The handoff supplies context for that person's assignment. Keep personal planning notes local and refer to authoritative contracts and retained evidence.

## Modeling and Experimentation Within Skills

Modeling makes an interpretation available for examination and revision. Exercise its consequential promises through assumptions, owners, state, effects, and relevant lifecycle transitions. A correction can reveal a misunderstanding across several views; revising the understanding includes reconsidering those consequences within scope. Stable semantic obligations and policies that can vary have different roles in the model.

Select feedback for the uncertainty. Conversation and reader tasks can reveal differences in meaning; experiments can test mechanisms; a thin working path can expose integration and operational behavior. A disposable prototype concentrates on learning, while a production path develops into the system under its verification obligations. An experiment uses a baseline, a question, a discriminating observation, and a stopping condition suited to the consequences. Stop or redirect when evidence supports the current purpose and next commitment, rather than pursuing completeness for its own sake.

Keep product evidence and method evidence distinct. A successful result establishes something about that result. Assessing whether a skill improves results requires comparable trials of the method. The [evaluation guide](EVALUATION.md) describes that comparison.

Personal analytics, shared reporting, and method studies can have separate collection scopes and destinations. Their chosen mechanisms follow applicable agreements and preferences. Focused comparisons define measurements and independent units before analyzing outcomes; repeated observations within a run do not create independent replications. The bundled [study guide](skills/improve-method/references/designing-a-study.md) covers measurement, comparison, and interpretation.

## Foundations

These sources inform the model and its practices:

* Abby Covert's [*How to Make Sense of Any Mess*](https://www.howtomakesenseofanymess.com/) connects intention, shared language, representations, baselines, and adjustment. Objects that participants can examine together expose differences in mental models; scope and scale follow what people need to understand.
* SEBoK's [life cycle models](https://sebokwiki.org/wiki/Life_Cycle_Models) describe lifecycle processes that can be applied concurrently, iteratively, and recursively.
* IBM's [account of the Unified Process](https://www.redbooks.ibm.com/redbooks/pdfs/sg247362.pdf), chapter 2, distinguishes phases from recurring disciplines whose emphasis changes over time and adapts process formality to project needs.
* The SEI report on [spiral development](https://www.sei.cmu.edu/library/spiral-development-experience-principles-and-refinements-spiral-development-workshop-february-9-2000/), particularly its six invariants, uses risk to select the next activity, effort, precision, and evidence for commitment. Requirements, architecture, plans, and relevant code develop as a mutually feasible whole.
* John Ousterhout's [lecture on designing abstractions](https://web.stanford.edu/~ouster/CS349W/lectures/abstraction.html) examines information hiding, interface complexity, concrete experience, and the costs of unnecessary layers. His freely published [second-edition extract](https://web.stanford.edu/~ouster/cgi-bin/aposd2ndEdExtract.pdf), chapters 6 and 21, develops useful generality and the choice of what matters to a caller or reader.
* Andrew Hunt and David Thomas's [*The Art in Computer Programming*](https://media.pragprog.com/articles/other-published-articles/ArtInProgramming.pdf) discusses prototypes, thin working paths, and feedback for deciding when work is complete.
* The freely available [Pragmatic Paranoia sample](https://www.informit.com/articles/article.aspx?p=2982114), topics 23-27 from *The Pragmatic Programmer*, connects contracts, semantic invariants, resource ownership, and small steps with feedback. Its practices require interpretation at the boundary and failure policy being designed.
