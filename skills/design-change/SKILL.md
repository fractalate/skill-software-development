---
name: design-change
description: "Develop a design that connects intended outcomes to behavior, responsibilities, boundaries, and contracts. Use when structure or approach needs a decision, a model needs refinement, or an implementation needs a sufficiently precise specification."
---

# Design Change

Develop a model that its intended participants can use to understand the subject and support the next decision or implementation. Work between concrete situations, candidate explanations, and evidence. Revise the understanding with the user as consequences become clear; the activities below can overlap and recur.

## Establish the Question

Read the relevant intent, models, behavior, vocabulary, interfaces, and constraints. Identify who needs the model, what they need to understand or decide, and which commitment depends on it. Distinguish the current system from intended behavior and tentative choices. Reuse adequate understanding and keep links to material evidence.

Choose the next inquiry from the consequences of being wrong and the cost of learning more. A missing shared meaning may need a conversation; uncertain feasibility may need a probe. Make obligations precise where guessing would threaten the next commitment. Leave choices flexible where early precision would constrain an uncertain solution. This determines how much work is useful without requiring a complete specification first.

## Develop a Shared Interpretation

Use concrete work to discover the important concepts, relationships, state, and rules. Select examples from the intended scope, including a known variation that could challenge a shared contract. Determine which differences change the concepts, which belong behind a boundary, and which challenge the desired outcome. Examine actual needs without designing facilities for imagined future ones.

Offer a provisional explanation and a revisable representation while important choices are still open. Explain what a proposed boundary reveals, what it hides, and why it fits the purpose. A sketch, short trace, or example can expose a misunderstanding before a polished document does. When meaning is consequentially uncertain, invite the user to interpret or change that representation and compare the result with the intended meaning. Clarify unfamiliar terms in context; a definition that relies on another disputed term has not resolved the difference.

When a discovered constraint conflicts with an agreed outcome, turn the conflict into a decision path. Explain the consequence, feasible alternatives, and a recommendation grounded in the participants' needs. Verify external facts when needed and distinguish missing evidence from an unresolved preference. Before treating an unresolved choice as a blocker, identify the smallest commitment that depends on its answer and what would fail without it. Consider whether a smaller useful outcome can proceed without assuming that answer. Resolve consequential choices through the project's decision process, then carry the direction into the affected intent, model, and plan. Independent authorized work can continue while dependent choices remain open.

## Compare Structures and Representations

Develop a consequential boundary together with short success and failure traces of the promise the next commitment relies on. Use what they expose to compare plausible arrangements, including a simpler approach, and revise the provisional explanation before elaborating dependent views. Reuse adequate evidence and keep the exercise proportionate to the uncertainty. Locate rules and knowledge with clear owners; keep decisions that change together coherent and hide implementation choices that callers need not know. A somewhat general interface can simplify current work even without another consumer. Judge its usefulness by the complexity and special cases it removes, while keeping it easy to use for today's needs. Reuse suitable local patterns and established components, explaining their fit and costs. Respect the project's chosen technologies and requirements.

Evaluate each boundary through what a reader or caller must learn, what can be understood independently, and which changes cross it. Consider joining related responsibilities as well as splitting them. Additional interfaces, layers, and shorter units can increase total complexity. Make ownership of mutable values and external effects explicit where they affect the contract. Choose effect separation when its reasoning and verification benefits justify its cost.

Discover abstractions through particulars; present the resulting explanation through the concepts needed to understand them. Establish the common account and vocabulary before elaborating variations. Keep an overview when it helps navigation, with independently useful detail in focused sections or linked models. Choose peer or nested views from the relationships and reader tasks, rather than requiring either structure. Give detailed contracts authoritative homes, including cross-boundary invariants; summaries direct readers there.

For each significant detail, identify the understanding, decision, or invariant it supports at this level. Move mechanism detail to a more precise representation when useful, preserving the obligation it realizes. Choose diagrams by their purpose, scope, and viewing context. Keep lasting models declarative, with rationale needed to understand consequential choices. Distinguish intended design from implemented capability without turning the model into task progress or conversation history.

## Exercise and Revise

Derive exercises from the model's consequential promises. Identify the assumptions, responsible owners, guaranteed outcomes, and invariants at the relevant boundaries. Trace representative success, boundary, and failure situations through decisions, state, effects, and dependency directions, including transitions the contract forbids. Identify types, contracts, or checks that can enforce important rules when that precision is needed. Follow a plausible change or intended variation to see which knowledge must move together. Check shared entry points and resources against the application's purpose even when only one capability is being built.

Follow decision knowledge as well as visible state. Successful handling can change future behavior without producing visible output. Where recovery matters, trace what can be restored and what evidence distinguishes completed work, failed attempts, and work never attempted. Separate stable semantic obligations from policies that can legitimately vary; derive waiting, loss, retry, and recovery from the agreed requirements. A dependency can silently settle a policy, such as requiring durability before continued service. Discuss an unresolved consequential tradeoff before fixing it.

Where effect independence is promised, follow actual call order and failures through other outcomes. Exercise sustained slowness or unavailability as well as immediate errors: examine admitted work, retained identities, memory, and recovery. Follow startup, cancellation, stopping, and an alive participant making no progress when they can defeat the contract. Asynchronous execution alone establishes neither independence nor bounded resource use. Identify who releases resources and resolves waiting callers. Distinguish ordinary recoverable failures from broken internal assumptions; choose handling consistent with the contract.

Select feedback that can challenge the uncertainty: a reader using the model, a focused prototype, a simulation, or a thin integrated implementation when authorized. State what the observation would establish and what would change the judgment. Establish what information the semantics require before testing whether an existing representation can preserve it. Keep disposable learning artifacts distinct from production work. A successful feasibility probe does not establish shared meaning or the completeness of an expanded contract.

Use a correction to reconsider the interpretation and affected views, rather than only repair the cited sentence. Recheck related assumptions and names within scope. Revise an unsuitable boundary or simplify away unnecessary cases when that addresses the difficulty. Continue until evidence supports the present purpose and next commitment; further detail should answer a consequential remaining question.

## Deliver

Provide the model, rationale for significant choices, evidence from the exercises, and remaining uncertainty that affects its use. State which decision or bounded implementation it supports, what remains flexible, and what would justify revisiting it. When a model blocked planning, reconnect the revised contracts to the affected dependencies and next action. Use the project's information and evidence practices; a new document is unnecessary when an existing representation suffices.

Use feedback to revise the design within the requested scope. When the user asks for a design, stop with the design. A choice of approach or acceptance of a proposal settles a design question. Use other skills to support that decision within scope. When the request includes implementation, proceed from sufficient understanding for that step and bring consequential discoveries back into the model and plan.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect this skill's name and known version or content fingerprint to the design and actual review or experiment results. Keep proposed behavior distinguishable from observations of an implementation.
