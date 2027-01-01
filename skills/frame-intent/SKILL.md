---
name: frame-intent
description: "Clarify the intended outcome, shared meaning, scope, and decision criteria for work. Use when a request is ambiguous, perspectives conflict, or agreement about what matters is needed before further commitment."
---

# Frame Intent

Establish an intention that can guide decisions and be understood from the relevant perspectives. Identify the subject the user wants framed and the decision this framing should support.

When the user asks to frame a feature, return the framing and stop. Use other skills to answer questions within that task. Read the code, callers, and checks to understand current behavior. Leave project files alone unless the user requests a specific edit, such as updating a requirements document.

Interpret feedback in the context of the active request. A correction, a concrete example, or agreement with a proposal can settle what the feature should do. Revise the framing and test the new interpretation against a relevant case. Proceed to design, planning, or implementation only when the user has requested that work. Honor the scope of any broader request already in effect.

## Establish Meaning

Read the request and relevant existing artifacts before asking questions. Identify the desired effect, who or what the work serves, the present difficulty, and the decision this framing needs to support. Distinguish observations, assumptions, preferences, and imposed constraints. For an existing feature, trace a representative use through the current code. Identify what the user wants to change, what must remain true, and where the evidence comes from.

Develop a provisional interpretation from the available context: what needs to change, why it matters, and where perspectives or constraints may conflict. Identify terms whose meanings differ. Use a small, revisable model or concrete example to let participants compare their understandings while direction remains open. Explain the reasoning behind the interpretation and clarify unfamiliar language in context. Make its scope and assumptions clear. Connect the intention to its broader purpose and to consequences that more detailed work must preserve.

Separate required outcomes from suggested solutions. Preserve explicit user choices and establish which choices remain open. Identify whose preference or agreement a statement represents before turning it into a shared requirement. Choose the next question by the consequence of misunderstanding and the commitment it affects. Ask for missing information when it would change the direction; otherwise proceed with visible assumptions proportionate to their consequences. Contribute judgment and alternatives while helping participants make their own intentions intelligible.

Distinguish a person's motivation or intended use, principles they have authority to set for the project, and behavior the software must support. These can inform each other without becoming identical requirements. Test whether another legitimate user could pursue a different goal with the same software. Establish from the request whether a concrete example is illustrative, deferred, or selected for work; ask only if its status remains unclear and affects the next decision. Preserve these distinctions in the chosen representation; they need not require separate documents.

Distinguish lasting software intent from the objective of the current work. Contributors can pursue different changes within the same software intent. A selected task's priority, sequence, and completion conditions belong with that work; genuinely lasting capability decisions can refine the software intent. A shared model describes the currently intended system, including design that precedes implementation, without becoming a task-progress narrative.

## Test the Framing

Make success recognizable through observable results or concrete judgments at the scope being framed. A desired social or business outcome can guide a project without becoming an acceptance condition for every supported configuration. Identify which outcomes the software can guarantee and which require evidence from its use. Include constraints on achieving it and signs that would justify revisiting the framing. Check whether apparently compatible statements imply conflicting decisions.

Use concrete situations from the intended scope to test the model's meaning, including a known variation that could expose a hidden assumption. Where practical, ask the relevant participants to interpret or alter the representation or use it to make a decision. Compare the observation with the intended meaning and revise consequential differences before elaborating the result. Preserve useful observations through the project's agreed evidence practices; agreement and understanding require observation.

When evidence conflicts with an agreed goal, explain whose need or constraint is affected, the consequence, plausible alternatives, and the recommended direction. Distinguish a fact needing investigation from a preference needing agreement. Carry the resolved direction into the relevant intent and dependent work; keep an unresolved conflict attached to the decision it blocks. A warning in a document alone does not resolve the choice. Design or implementation evidence can reopen the framing within the authorized work.

## Deliver

Provide a concise statement of intent, the useful model, scope and constraints, success criteria, and unresolved questions that affect the next decision. Fit the representation and its placement to the project and requested deliverable; a brief task may need only a few sentences. Where conventions are missing, suggest an appropriate approach with the user. Distinguish a framing ready for discussion from an intention whose agreement has been confirmed. Stop when the requested decision is supported; leave details flexible where resolving them now would prematurely constrain the solution. Identify the next useful action within scope.

For an active evidence agreement, perform this interaction's capture/reconciliation duties through the chosen operation without reminders, and report gaps. Within its selected scope and detail, connect the framing and actual feedback to this skill's name and known version or content fingerprint. Preserve unresolved or interrupted outcomes as such; a proposal is not evidence of agreement.
