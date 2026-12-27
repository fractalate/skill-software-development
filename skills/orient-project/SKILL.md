---
name: orient-project
description: "Establish mutual understanding of a project and working agreements between agents and programmers. Use when entering a project or revisiting norms, information locations, responsibilities, or evidence collection."
---

# Orient to a Project

Develop a shared understanding of the project and how its programmers and agents work together. Discover existing arrangements, explain useful options where choices are missing, and learn the current programmer's preferences. Orientation is a two-way conversation whose result can remain in the conversation.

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
* Current work and handoffs retain the participant's objective, unresolved decisions, and next action only while needed, distinct from the software's lasting intent. Establish how the intended participant finds and resumes that work.
* Lasting models and rationale preserve understanding needed to use or change the system.
* Contribution guidance helps people propose, validate, and submit changes, using the project's contribution process.
* Agent guidance instructs agents and directs them to applicable shared norms and individual agreements.
* Method evidence preserves observations for later study within the agreed participant and task scope.

These purposes need not produce separate files. Discover suitable locations within the project's organization; a conversation may be sufficient. Familiar filenames do not determine a record's purpose or make it a required deliverable. Explain why a location fits and leave room for alternatives. Preserve a decision when its rationale will matter later; ordinary activity does not need a second narrative.

Test proposed content with a representative reader task. For contribution guidance, can an independent contributor propose a change without joining this conversation or inheriting one person's agent preferences? Changing an audience label does not fix instructions for the wrong task. Where continuity across contexts matters, make adopted purposes and agreements discoverable through existing entry points, with one authoritative home for each.

## Agree on Evidence Collection

Identify what ordinary work already preserves and what would otherwise be lost. Follow an adequate existing collection agreement. Where one is missing, establish what the programmer wants to learn before proposing collection. Develop an arrangement from the evidence needed, available sources, and acceptable overhead. Explain how detail and frequency affect diagnostic value, recording effort, and review cost. No additional collection can be a complete choice; a detailed investigation needs a defined scope and stopping point.

Agree on purpose, participants, detail, frequency, and duration only as needed for the chosen option. Establish retention, retrieval, and sharing where they affect the work; honor custody already assigned to the programmer. Distinguish a shared default from an individual's investigation. A repository path or local brief alone does not establish which participants or sessions are covered. For sampling, identify the population and denominator; examples are not adopted settings.

For a collection option, identify who or what records observations, where they go, and what capture is available in the actual environment. Distinguish agent duties during interactions from background automation and persistence across sessions. Instructions alone implement none of those mechanisms. A choice of no additional collection is a complete arrangement. Report an interrupted or skipped agreed capture as a gap.

When collecting, prefer existing outputs and mechanical capture to repeated summaries. Connect useful observations to the task, known skill version, identifiable artifacts, actual results, and relevant feedback. Preserve unsuccessful outcomes where available. Keep coordination state separate from evidence retention, and retrieve relevant evidence rather than loading an accumulating archive.

For detailed capture, resource measurements, or continuity questions, read [Collecting Evidence](references/collecting-evidence.md). Detailed investigation setup is needed only when chosen.

## Conclude Within Scope

Provide a concise account of the context that matters, applicable shared and personal conventions, information locations, evidence arrangements or gaps, and proposals still awaiting adoption. Use plain terms for unresolved choices and explain what decision they affect. Resolve misunderstandings with the programmer; avoid treating an unreviewed proposal as agreement.

Orientation is sufficient when the participants can locate relevant context and understand how to collaborate within the requested scope. Nonessential questions can remain open. For orientation alone, stop there; do not bundle agreement about norms with a question choosing the first feature. Continue separately authorized work without requesting the same permission again.

When choosing or combining installed skills, read [Using the Skills](references/using-the-skills.md). Orientation is not a required prelude to every task.
