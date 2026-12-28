# Development Flow and Skill Selection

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

A commitment allocates effort or makes a choice harder to reverse. Before a consequential commitment, examine the assumptions it depends on and the evidence needed to support it. New evidence can change the model, the plan, or the intention itself.

Planning tests whether the existing model can support the proposed work under actual constraints. A contradiction can make model revision the next outcome: identify the mismatch, propose the affected concepts or contracts for revision, revise within the authorized scope, then resume planning from that model. An unresolved model defect should remain visible rather than being hidden in implementation tasks. Implementation can discover a later contradiction and return work to the same model-and-plan feedback path.

The project's lifecycle and working practices give activities their immediate purpose and emphasis. Activities can recur or proceed concurrently; their sequence depends on the project's dependencies, uncertainty, and constraints. Development continues as outcomes are observed in use and new needs emerge.

## Project Orientation

Orientation establishes mutual understanding between agents and programmers about a project's context and their collaboration. In an existing project, it discovers relevant organization, guidance, and information locations. In a new project, it helps establish useful norms with the user. Reuse an adequate orientation and revisit it when relevant circumstances change.

The project determines how work is coordinated and how models, status, experiments, and evidence are kept. Shared defaults and individual preferences have explicit scopes; instruction placement and data storage are separate choices. Skills can suggest compatible arrangements where needed. Orientation distinguishes understanding a practice, adopting a convention, and requesting its execution. It requires no particular project layout, tracker, record format, or lifecycle.

For an orientation-only request, shared context and working agreements are a complete result. Selecting a first product version or changing project artifacts belongs to work the user also requests. Orientation within an implementation request supplies necessary context and allows that authorized work to continue.

Evidence from normal use can later support study and improvements to the skills. Its detail, frequency, capture, retention, retrieval, and sharing follow the project's arrangements, including a choice of no additional collection. Developing the skills in this repository and using them in another project have separate organizational contexts.

## Abstraction and Communication

The useful level of abstraction is relative to the subject, audience, and decision. It determines which concepts and relationships are visible and which details can be hidden. There is no required inventory of levels.

Moving toward broader concerns asks what a detail means for the surrounding purpose. Moving toward greater precision asks how a concept is realized and what must remain true. Moving between perspectives asks which meanings and constraints must be shared. Keep the connections between these views clear enough to follow the consequences of a decision.

Phase and abstraction both influence skill selection. A later discovery may require reframing intent; detailed work may require a new design decision. The skill must address the work needed now at the level where that work can be understood and acted on.

## Choosing and Combining Skills

Use the [skill catalog](README.md#skills) to identify the immediate result needed. Establish the subject and surrounding constraints, the intended communication, and the uncertainty that matters to the next commitment. Reuse adequate models and decisions already available.

Framing and planning establish direction and commitments. Design develops the structure, behavior, and contracts that a decision requires. Implementation realizes the change. Verification examines what the result establishes, and release carries a prepared result into use. Investigation can resolve a consequential question wherever it arises. Method improvement evaluates how the work is done.

Choose the smallest useful scope. An explicit request for implementation with sufficient context can begin with implementation. A request for a design can end with a design. Move between skills when findings require a different kind of work, while respecting the authorized task.

Planning organizes effort and commitments; design determines the structure and behavior of the solution. Verification assesses a claim about a result; investigation resolves a question that affects a decision. Each skill includes the local modeling and experimentation its task needs. Use another skill when its distinct result becomes useful.

A working draft supplies evidence for structural refinement. Follow an ordinary path, a consequential failure, or a plausible change to examine responsibility, state ownership, and what callers must understand. Revise the structure and reconnect discoveries to the model. This applies the collection's modeling and feedback practices to code without prescribing a style, architecture, or separate phase for every edit.

A handoff carries the intention, relevant model and decisions, constraints, and evidence needed by its next consumer. Preserve uncertainties that can change the next action, the action's owner and authorization, and corrections or cancellations that affect what remains to do. Scale the representation to the task; existing artifacts or a concise explanation may be sufficient.

## Modeling and Experimentation Within Skills

Modeling makes the important reasoning available for examination. An experiment tests an assumption that can affect a decision. Use a baseline, a question, a discriminating observation, and a stopping condition suited to the consequences. Routine checks can verify a clear requirement; consequential uncertainty may justify a focused experiment.

Keep product evidence and method evidence distinct. A successful result establishes something about that result. Assessing whether a skill improves results requires comparable trials of the method. The [evaluation guide](EVALUATION.md) describes that comparison.

Personal analytics, shared reporting, and method studies can have separate collection scopes and destinations. Their chosen mechanisms follow applicable agreements and preferences. Focused comparisons define measurements and independent units before analyzing outcomes; repeated observations within a run do not create independent replications. The bundled [study guide](skills/improve-method/references/designing-a-study.md) covers measurement, comparison, and interpretation.

## Foundations

These sources inform the model and its practices:

* Abby Covert's [*How to Make Sense of Any Mess*](https://www.howtomakesenseofanymess.com/) connects intention, shared language, representations, baselines, and adjustment.
* SEBoK's [life cycle models](https://sebokwiki.org/wiki/Life_Cycle_Models) describe lifecycle processes that can be applied concurrently, iteratively, and recursively.
* IBM's [account of the Unified Process](https://www.redbooks.ibm.com/redbooks/pdfs/sg247362.pdf) distinguishes phases from recurring disciplines whose emphasis changes over time.
* The SEI report on [spiral development](https://www.sei.cmu.edu/library/spiral-development-experience-principles-and-refinements-spiral-development-workshop-february-9-2000/) connects iteration to risk reduction and evidence for commitment.
* John Ousterhout's [lecture on designing abstractions](https://web.stanford.edu/~ouster/CS349W/lectures/abstraction.html) examines information hiding, interface complexity, and the costs of unnecessary layers.
* Andrew Hunt and David Thomas's [*The Art in Computer Programming*](https://media.pragprog.com/articles/other-published-articles/ArtInProgramming.pdf) discusses prototypes, thin working paths, and feedback for deciding when work is complete.
