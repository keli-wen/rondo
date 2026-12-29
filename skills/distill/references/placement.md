# distill: placement & pruning rules

Read this before writing or updating durable repository documentation (`contexts/`, ADRs, or root contracts) during `/distill`.

## 1. Locate the canonical home

Find the repository's existing placement rules first — start from `AGENTS.md` (if present), `contexts/CONTEXT_MAP.md`, ADR conventions, or directory READMEs. The repo's own placement rules always override generic defaults.

Match carrier to decision type:
- **Domain specs, architecture boundaries, research, decision rationale, and project axioms** → `contexts/` (or the repo's equivalent `docs/` / ADR home).
- **Global invariants, review calibration, workflow routing, and runnable checks** → update the existing canonical root contract (`AGENTS.md`, `REVIEW.md`, `WORKFLOW.md`, `verify/README.md`) rather than creating a duplicate copy in `contexts/`.
- **No context system yet** → propose ONE clean location to the user before creating any file.

## 2. One fact, one home (write new = delete old)

- Before creating a file or section, check whether an owner already exists. Update or replace the existing owner instead of creating a second source of truth.
- **Explicitly delete or overwrite superseded conclusions, retired examples, and prose rules now enforced by code/types/tests.** Never append a contradicting paragraph while leaving stale guidance alive above it.
- Reference already-persisted artifacts (issues, PRs, commits) by link/path instead of copying them.

## 3. Match house style and verify placement

- Read one or two neighboring docs first and mirror their structure, language, headings, and naming conventions.
- Register newly created docs in `CONTEXT_MAP.md` (or the repo's registry) in the same change.
- Run the repo's link/doc validator if one exists, and report the exact paths created, updated, and pruned. Do not commit or push unless explicitly authorized.
