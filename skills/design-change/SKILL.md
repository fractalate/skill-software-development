---
name: design-change
description: "Develop a design that connects intended outcomes to behavior, responsibilities, boundaries, and contracts. Use when structure or approach needs a decision, a model needs refinement, or an implementation needs a sufficiently precise specification."
---

# Design Change

Create a model precise enough to support the next decision or implementation. Choose its abstraction level from the communication and commitment it must support. A design may refine an existing part or establish a new structure.

## Understand the Subject

Inspect relevant requirements, existing behavior, vocabulary, interfaces, and constraints. Distinguish the current system from the proposed system. Identify the intended outcome and which decisions are open. Keep links to evidence that materially supports the design.

Model the concepts, relationships, behavior, and rules that matter at this level. Include important state changes, invariants, ownership, and interactions. Surface ambiguity in terms and requirements. Separate desired behavior from implementation choices while preserving genuine technical constraints.

## Choose Boundaries and Representations

Use representations that let the intended audience examine the decision. Connect broader intent to the responsibilities and contracts that realize it. Add detail where someone would otherwise need to guess; leave unrelated decisions open.

Apply responsibility boundaries to the representation as well as the implementation. Keep a small overview and make independently useful detail accessible through focused sections or linked models. Give each detailed contract an authoritative home, including invariants that cross boundaries; summaries direct readers there. Split when it helps a reader work on a responsibility without loading unrelated detail, rather than at an arbitrary document length. Keep lasting models declarative and distinguish intended design from implemented behavior.

Begin with established practices and explain their fit:

* Place a rule or decision with a clear owner, keeping knowledge that changes together coherent.
* Hide implementation decisions behind interfaces that reduce what a caller must understand. Evaluate an interface by the useful complexity it hides; extra layers and pass-through helpers have costs.
* Make important state, mutation ownership, and invalid transitions explicit. Use types, contracts, or checks where they can enforce the rules.
* Isolate external effects when that improves reasoning and verification. Keep the cost of the separation proportionate to its benefit.
* Reuse suitable local patterns and established components. Introduce broader abstractions when there is evidence of shared behavior or a concrete need for variation.

For a consequential open choice, compare plausible alternatives, including a simpler approach. Explain the forces, costs, and conditions that favor the choice. Respect the project's chosen technologies and requirements.

Before fixing a dependency, check which user-visible policy it would settle. For example, requiring a record to be saved before returning a result chooses durability over continued service during a write failure. Establish that tradeoff from agreed requirements or a justified assumption within the authorized scope; discuss consequential unresolved preferences. Keep tentative choices identifiable in diagrams and text. Neither blocking nor best-effort side effects are universal defaults.

## Exercise the Design

Walk representative success, boundary, and failure situations through the model. Trace where decisions and effects would be owned in implementation, including the dependency directions. Follow a plausible change or nearby consumer to see which knowledge must move together. Check shared entry points and resources against the application's purpose, even when only one capability is being built. Keep the exercise concrete enough to expose accidental coupling without inventing a framework for hypothetical needs.

Follow failures of consequential side effects through the primary outcome and actual call order. Where continued operation is required, exercise sustained slowness or unavailability as well as immediate errors: examine queues, retained identities, memory, and recovery. Follow startup, cancellation, stopping, and an alive participant making no progress when they affect the contract. Moving work asynchronously does not by itself establish independence or bound resource use. Choose waiting, loss, backpressure, and recovery behavior that fit the agreed policy without silently adding a stronger guarantee.

Investigate uncertainties that could change the design with a focused prototype, simulation, or other bounded experiment. State the question and evidence sought. Distinguish disposable learning artifacts from production work. Revise the model when observations contradict it.

## Deliver

Provide the design, rationale for significant choices, behavior or contracts needed by the next consumer, and a verification approach. When revising a model that blocked planning, make the changed assumptions/contracts and remaining uncertainty explicit so planning can resume from that model. Use representations and information locations suited to the project; propose missing conventions with the user. Preserve relevant observations through the project's evidence practices. State unresolved assumptions and what would justify revisiting them. Stop at sufficient precision for the requested decision; implementation discoveries can prompt further refinement. Continue into implementation when it is also requested; accepting a design alone does not expand the assignment.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect this skill's name and known version or content fingerprint to the design and actual review or experiment results. Keep proposed behavior distinguishable from observations of an implementation.
