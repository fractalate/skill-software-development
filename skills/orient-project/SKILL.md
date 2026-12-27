---
name: orient-project
description: "Establish mutual understanding of a project and working agreements between agents and programmers. Use when entering a project or revisiting norms, information locations, responsibilities, or evidence collection."
---

# Orient to a Project

Develop a shared understanding of the project and how its programmers and agents work together. Discover existing arrangements, explain useful options where choices are missing, and learn the current programmer's preferences. Orientation is a two-way conversation whose result can remain in the conversation.

## Understand the Project and the Request

Read the request and relevant project guidance. Inspect enough artifacts and available tools to understand the project's general purpose, vocabulary, participants, current state, and constraints. Map where authoritative information lives and how work moves between people and artifacts. Reuse adequate context; a new repository does not necessarily need a new process.

Identify what the user asked orientation to accomplish. An orientation-only request ends with shared context and working agreements. Choosing a first product version, planning features, or changing the repository requires scope supplied by the user's request. When orientation accompanies an authorized change, establish only the context needed and continue that change.

## Develop Working Agreements

Start with existing conventions and explicit choices. Discuss gaps that affect collaboration, such as where current work is tracked, what agents may complete independently, and what the programmer wants to review. Offer concrete proposals with their purpose and maintenance cost. Ask focused questions that can change an arrangement; avoid a comprehensive questionnaire or reopening settled choices.

For a convention that needs establishing, distinguish:

* Its scope: the shared project, this programmer, or a temporary task or investigation.
* Who chooses it and who performs the actions it describes.
* Where its instructions belong and where resulting artifacts or data belong.
* Its useful duration and any override or review point.

A programmer's personal preference can coexist with a different project default. Shared instructions can govern data retained locally. Clarify scope when it changes the proposed arrangement rather than assuming either shared or personal ownership.

For example, “For me, leave commits to human review” is a personal preference. “Contributors collect evidence this way unless they override it” describes a shared default, even if the records stay outside version control. A workflow description such as “discuss, finish, commit” leaves the actor and timing of the commit unresolved.

Keep understanding a practice, adopting a proposed convention, and carrying out an action distinct. Use authorization already given; agreement about how work happens does not by itself request every action in that workflow. For orientation alone, present proposed repository changes for adoption. Apply them when the user has also requested that work.

## Choose Information Locations by Purpose

Before proposing a record, identify who will use it, what it helps them do, and how long it needs to remain useful. Fit it to existing arrangements:

* Product documentation explains capabilities, behavior, and setup in their actual state; proposed behavior remains identifiable as proposed.
* Current work and handoffs retain the objective, unresolved decisions, and next action only while needed.
* Lasting models and rationale preserve understanding needed to use or change the system.
* Agent guidance communicates applicable working conventions; method evidence preserves observations for later study.

These purposes need not produce separate files. A README is not an automatic home for intentions, working practices, or a decision journal. Preserve a decision when its rationale will matter later; ordinary activity does not need a second narrative. The skills prescribe no directory layout, naming scheme, tracker, or record format.

## Agree on Evidence Collection

Identify what ordinary work already preserves and what would otherwise be lost. Follow an adequate existing collection agreement. Where one is missing, offer options suited to the purpose and explain their costs:

| Option | Value and cost |
| --- | --- |
| No additional collection | No added recording work; later study is limited to existing artifacts and feedback. |
| Lightweight metrics | A few agreed counts or outcomes at low recording cost; limited context for explaining failures. |
| Sampled detailed evidence | More context for selected work with less overall overhead; unsampled events remain unknown. |
| Detailed capture for a bounded investigation | Richer diagnostic evidence at greater recording and review cost; needs a defined scope and stopping point. |

Agree on purpose, detail, frequency, retention, retrieval, and sharing only as needed for the chosen option. Distinguish the project default from individual overrides, including their scope and duration. For sampling, identify the population and denominator; examples are not adopted settings.

For a collection option, identify who or what records observations, where they go, and what capture is unavailable. Instructions do not implement automatic collection, sampling, expiry, or cross-project preferences. A choice of no additional collection is a complete arrangement. Report an interrupted or skipped agreed capture as a gap.

When collecting, prefer existing outputs and mechanical capture to repeated summaries. Connect useful observations to the task, known skill version, identifiable artifacts, actual results, and relevant feedback. Preserve unsuccessful outcomes where available. Keep coordination state separate from evidence retention, and retrieve relevant evidence rather than loading an accumulating archive.

## Conclude Within Scope

Provide a concise account of the context that matters, applicable shared and personal conventions, information locations, evidence arrangements or gaps, and proposals still awaiting adoption. Resolve misunderstandings with the programmer; avoid treating an unreviewed proposal as agreement.

Orientation is sufficient when the participants can locate relevant context and understand how to collaborate within the requested scope. Nonessential questions can remain open. For orientation alone, stop there; do not bundle agreement about norms with a question choosing the first feature. Continue separately authorized work without requesting the same permission again.

When choosing or combining installed skills, read [Using the Skills](references/using-the-skills.md). Orientation is not a required prelude to every task.
