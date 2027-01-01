# Local work and handoffs

Use the root of the project being changed. In Git use the checkout root. Read the active request and project guidance. Use the work ID given by the user or the unique matching directory under `.local/work/`. Inspect titles and relevant pages to confirm a match. For new work, choose an unused lowercase kebab-case ID describing the outcome, such as `queue-preview`. Use only lowercase ASCII letters and digits separated by single hyphens, up to 100 characters. Reserve `sessions` for tracking without a work item. Resolve consequential ambiguity before editing. Keep the same ID during revisions and handoffs. For a maintainer study, use a study ID under `.local/studies/` with the same naming and storage rules.

## Before writing

1. If the collector is installed, run `python3 /path/to/skill-debug/scripts/debug.py prepare` from the project root to check storage and establish a local Git exclusion. Check that the local paths belong to this checkout and contain no symlinks. In Git use `git ls-files -- .local/` to check for tracked files. Never write private material to a tracked target. Use `git check-ignore -v -- .local/work/queue-preview/INTENT.md` with the actual destination. If needed, append `/.local/` once to the local exclude file reported by `git rev-parse --git-path info/exclude`. Verify the exclusion for each destination. Keep shared ignore rules under project control.
2. Create only the required directories with owner access. Use exclusive creation for a new work ID. When resuming, read existing files and check for concurrent edits before saving. If private storage is unavailable, provide the page or plan in the conversation, identify the missing file and continue independent authorized work.
3. Use these checks for local tracking and assessments too. For a non-Git project, use its local exclusion mechanism and verify the intended paths.

## Continue the work

Read the request, `INTENT.md`, `PLAN.md` if present, and the current project state. Treat the latest user decision as authoritative. Compare the recorded assumptions with actual contracts and checks. Locate the next actionable increment or the decision blocking it. Always compare the current intent with each relevant plan entry. A reviewer may have changed only the intent. Recheck affected completed entries before treating them as done. Keep unverified dependent work pending or blocked.

A handoff names the work ID and paths, the next observable outcome, what must be preserved, and the check or decision that enables progress. For an authorized handoff, pass both files and the relevant project state to the next contributor. Keep private logs local. When a request ends at framing, evaluation, or planning, stop at that result. When implementation is authorized, carry the same ID through all necessary steps without a separate approval for each.
