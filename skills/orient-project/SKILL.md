---
name: orient-project
description: "Establish project context and working agreements, including session-evidence collection. Use when entering a project, revisiting norms, or enabling, pausing, resuming, or diagnosing evidence capture."
---

# Orient to a Project

Develop a shared understanding of the project and how its programmers and agents work together. Discover existing arrangements, explain useful options where choices are missing, and learn the current programmer's preferences. Orientation is a two-way conversation whose result can remain in the conversation.

For a session-evidence request, use the relevant agreement and capture guidance without restarting project orientation. Enabling, pausing, resuming, and checking capture are actions to carry out within the request, not merely options to describe.

## Understand the Project and the Request

Read the request and relevant project guidance. Inspect enough artifacts and available tools to understand the project's general purpose, vocabulary, participants, current state, and constraints. Map where authoritative information lives and how work moves between people and artifacts. Reuse adequate context; a new repository does not necessarily need a new process.

Locate the installed skills' source and revision record when available. Use its resolved commit and any recorded local modifications to identify the method in use. Missing provenance is a gap to report, not a reason to guess a revision or restart installation.

Reflect the understanding that affects collaboration, rather than reciting an inventory. When a capability list leaves the practical context unclear, ask who uses the project, in what situation, and what existing knowledge or constraints matter. The programmer may be speaking as an owner, contributor, operator, or experiment participant; those roles need not share the same goals or authority. Learn enough context to make useful proposals without turning orientation into product design.

Identify what the user asked orientation to accomplish. An orientation-only request ends with shared context and working agreements. Choosing a first product version, planning features, or changing the repository requires scope supplied by the user's request. When orientation accompanies an authorized change, establish only the context needed and continue that change.

## Develop Working Agreements

Start with existing conventions and explicit choices. Discuss gaps that affect collaboration, such as where current work is tracked, what agents may complete independently, and what the programmer wants to review. Offer a concrete proposal with its purpose, fit to the programmer's goals, and maintenance cost. Where another arrangement could serve a different priority, explain that tradeoff. Invite the programmer to question the recommendation or suggest an approach better aligned with their goals; discussion need not be limited to accepting or rejecting it. Routine choices need no menu, and settled choices need no renewed approval.

Develop options from the project's actual practices, participants, and constraints. Examples illustrate distinctions rather than enumerate the available choices. When a recommendation depends on changing tools or external practices, verify the relevant current facts before relying on them. Evaluate fit to the intended work instead of treating a familiar convention as the default answer.

For a convention that needs establishing, distinguish:

* Its scope: the shared project, an individual agreement, or a temporary task or investigation, including which participants it covers.
* Who chooses it and who performs the actions it describes.
* Where its instructions belong and where resulting artifacts or data belong.
* Its useful duration and any override or review point.

A programmer's personal preference can coexist with a different project default. Shared instructions can govern data retained locally. Clarify scope when it changes the proposed arrangement rather than assuming either shared or personal ownership.

For example, "I handle commits" can govern this agent collaboration without assigning other developers' commits to that person. A collection agreement can cover one participant without enrolling everyone using the repository. A workflow description such as "discuss, finish, commit" leaves the actor and timing of the commit unresolved.

Keep understanding a practice, adopting a proposed convention, and carrying out an action distinct. Use authorization already given; agreement about how work happens does not by itself request every action in that workflow. For orientation alone, present proposed repository changes for adoption. Apply them when the user has also requested that work.

## Choose Information Locations by Purpose

Before proposing a record, identify who will use it, the task it helps them perform, whose agreement it expresses, and how long it needs to remain useful. Choose its location from that purpose and existing arrangements:

* Product documentation explains capabilities, behavior, and setup in their actual state; proposed behavior remains identifiable as proposed.
* Plans and current work retain the participant's objective, unresolved decisions, and next action only while needed. Identify the user's local work directory and how the participant resumes work from it. Check that planning files are outside the repository or locally excluded and untracked. If a location is needed, propose one suited to the user's environment. A handoff can communicate the next action directly to its recipient.
* Lasting models and rationale preserve understanding needed to use or change the system.
* Contribution guidance helps people propose, validate, and submit changes, using the project's contribution process.
* Agent guidance instructs agents and directs them to applicable shared norms and individual agreements.
* Method evidence preserves observations for later study within the agreed participant and task scope.

These purposes need not produce separate files. Discover suitable locations within the project's organization; a conversation may be sufficient. Familiar filenames do not determine a record's purpose or make it a required deliverable. Explain why a location fits and leave room for alternatives. Preserve a decision when its rationale will matter later; ordinary activity does not need a second narrative.

Test proposed content with a representative reader task. For contribution guidance, can an independent contributor propose a change without joining this conversation or inheriting one person's agent preferences? Changing an audience label does not fix instructions for the wrong task. Where continuity across contexts matters, make adopted purposes and agreements discoverable through existing entry points, with one authoritative home for each.

## Agree on Evidence Collection

Establish whose question collection serves. Personal session analytics, project or organization reporting, and evaluation of a skill can have different consumers, authority, participants, and records. Read applicable committed repository guidance as well as requester instructions and established personal preferences. Distinguish shared requirements from overridable defaults and personal choices, keeping their scopes and destinations identifiable. One profile does not silently enroll other participants, override another applicable rule, or authorize sharing raw records. Resolve genuine conflicts through the relevant authority rather than inventing a universal precedence rule.

Make diagnostic depth a visible orientation choice. Reuse an adequate existing choice without reopening settled terms, state what it currently captures, and keep changing it discussable. Where a choice is missing, establish the purpose and offer permitted, proportionate alternatives, which may include no additional capture, lightweight counters/outcomes, selected categories or sampled detail, or full authorized public records and available usage for a bounded period. These are combinable examples, not fixed tiers or defaults. Explain diagnostic value, recurring effort, and review cost; do not assume that using the skills or requesting orientation selects full collection.

Check the proposed level, sources, storage, retention, and sharing against both requester boundaries and applicable committed rules before collecting. A shared default can permit a personal choice; a scope restriction is not permission to capture elsewhere merely because files are uncommitted. Identify any unresolved overlap or conflict and clarify only the affected authority or choice before that capture proceeds. Continue independent work where useful. No additional capture is a complete option for an optional profile; explain any independently applicable shared collection it does not change. Lightweight arrangements need not create a collector, transcript, or new tracking structure.

Agree on participants, detail, frequency, duration, retention, retrieval, and sharing only as needed. Personal configuration belongs in the user-controlled location chosen for it; shared policy and resulting evidence may live elsewhere. Honor assigned custody. A repository path or brief alone does not establish applicability. For sampling, identify the authorized population, unit, and denominator; examples are not adopted settings.

Separate requested evidence, available capability, the chosen operation, and verified coverage. A collection request does not choose a local log, filesystem, persistent host, background service, saved script, or foreground duty. To enable capture, resolve only consequential missing terms, apply the existing preferences, register the covered source and effective boundary, perform the chosen capture operation, and verify the resulting records or authoritative capture receipt. Return their retrieval location, active categories, coverage, and gaps. An enabled setting, agreement, or collector test alone is insufficient to report successful activation.

When recurring capture is adopted, establish how its instructions and current status are discovered at covered interaction boundaries and across the requested continuation scope. Carry out those duties without user reminders, including during ordinary work and status questions. Apply pause/resume/category changes before extending capture and report unavailable or interrupted collection instead of silently skipping it. Do not promise idle or cross-session capture unsupported by the chosen system.

When collecting, reuse adequate outputs and the chosen capture operation. Connect observations to the task, known skill version, identifiable artifacts, actual results, and feedback, including unsuccessful work. Keep retained evidence separate from working context; retrieving relevant observations need not load an accumulating archive. Greater efficiency must preserve the agreed method, detail, and sharing boundaries.

For activation, ongoing capture, status, or pause/resume, read [Session Evidence](references/session-evidence.md). For policy scope, sampling, resource measurements, or investigation-version continuity, read [Collecting Evidence](references/collecting-evidence.md) as needed. Ordinary project orientation requires no detailed investigation setup.

## Conclude Within Scope

Provide a concise account of the context that matters, applicable shared and personal conventions, information locations, evidence arrangements or gaps, and proposals still awaiting adoption. Use plain terms for unresolved choices and explain what decision they affect. Resolve misunderstandings with the programmer; avoid treating an unreviewed proposal as agreement.

Orientation is sufficient when the participants can locate relevant context and understand how to collaborate within the requested scope. Nonessential questions can remain open. For orientation alone, stop there; do not bundle agreement about norms with a question choosing the first feature. Continue separately authorized work without requesting the same permission again.

When choosing or combining installed skills, read [Using the Skills](references/using-the-skills.md). Orientation is not a required prelude to every task.
