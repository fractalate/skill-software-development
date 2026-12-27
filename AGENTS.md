# Repository Guidance

This guidance governs maintenance of this collection. Projects using the skills establish their own organization and working norms.

## Writing

Write project documentation declaratively: describe its subject, purpose, and operation. Keep conversational history, revision narratives, and temporary status out of durable documents. The README may contain one brief work-in-progress note linking to `WORK.md`. Preserve the reading list unless the user requests changes.

Use ASCII punctuation in source and documentation: straight double quotes, straight apostrophes, and -- for an em dash.

Project-specific case studies, source conversations, and assessments are private working material. Keep them in locally excluded or separate private storage. Public documents contain general findings and synthetic evaluation cases; publishing source material or identifying its project requires explicit authorization.

## Work State

Use `WORK.md` as a temporary, compact snapshot of the active objective, open decisions, next action, completion condition, and deferred work. When resuming work, read it if it exists. Update the affected section when a decision or change makes it stale; routine activity requires no entry.

Let the file grow as work is identified and shrink as work is completed. Remove completed work and resolved questions; replace superseded statements. Put lasting conclusions in the relevant documentation. Git preserves previous revisions. Avoid dated entries, session summaries, and append-only activity logs.

When the work it tracks is complete, delete `WORK.md` and remove the corresponding README status note and link. Create it again only when new work needs tracking.

Create a separate decision or experiment record only when its rationale or evidence is needed for future work. Link to that record instead of duplicating it in `WORK.md`.
