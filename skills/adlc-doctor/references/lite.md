# adlc-doctor: lite

Read this for a fast, read-only diagnosis of the repo's ADLC setup and always-on agent instructions. Do not edit any files in lite mode.

## 1. Locate the always-on surface

Find every file loaded unconditionally into the prompt:

- Root and nested `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` (resolve symlinks so `AGENTS.md -> CLAUDE.md` is counted once, and note the link).
- Always-on rule files (e.g. `.agents/rules/*.md` or `.claude/rules/*.md` without path scoping), plus any repo-local catch-all skill (`.agents/skills/<repo>-dev/`, `.claude/skills/<repo>-dev/`) referenced as a workflow hub.
- Measure exact **lines and bytes** (`wc -l -c`) for each unique file and for the combined always-on total.

If no always-on entry file exists yet, inspect the repo's build/test tooling, docs, and CI instead, summarize its ADLC readiness gaps (missing entry routing, durable `contexts/`, or runnable `verify/` catalog), and offer `/adlc-doctor init`.

## 2. Score across 6 axes

Inspect the files and check each axis with concrete `file:line` evidence:

1. **Size & truncation budget**: Target `< 120 lines` and `< 8 KB` per primary entry file (`> 15 KB` or `> 200 lines` is a warning; `> 22 KB` risks silent tail truncation in common harnesses — check what sits at the bottom!).
2. **Always-on bloat, no-op sediment & hidden-hack wrappers**: Flag content that only matters for a subset of tasks — historical decision tables, multi-page runbooks, module specs, style prose, or step-by-step SOPs that belong in `contexts/`, `docs/`, or root ADLC contracts. Also flag **no-op prose** (generic engineering platitudes that could appear unchanged in another repo, instructions frontier models already obey by default, or prose repeating what types/linters/tests enforce) and **kitchen-sink project router skills** (`.agents/skills/<repo>-dev/`) that wrap repo workflows behind extra hops of indirection (`.agents/skills/` belongs to reusable capability or framework skills).
3. **Scenario routing & grouping**: Does the entry tell an agent *where to read next* for the repo's main workflows (modules/domains, dispatch/review, debugging/ops, external tools, doc maintenance)? Flag either missing pointers or a single monolithic catch-all table that mixes unrelated scenarios.
4. **Stale, conflicting, or cross-contract clashing rules**: Spot rules referencing deleted files/scripts, contradicting newer docs or tests, duplicating what linters/schemas/scripts already enforce (note: diff-judgment blind spots in `REVIEW.md` such as missing unit regression assertions or unit-vs-E2E tier fit are *not* script duplication), or micromanaging model reasoning. Also flag `verify/` anti-patterns: flat test graveyards named by version/ticket (`v1-*`, `*-123.test.*`), hand-maintained test-inventory tables or regex router scripts fighting lazy `run all`, source-text substring assertions (`?raw`) posing as behavioral tests, or missing test-authoring guidance (`verify/RULES.md` / `WORKFLOW.md`). When sibling ADLC contracts (`WORKFLOW.md`, `REVIEW.md`, `SIMPLIFY.md`, `DESIGN.md`) or executable workflow scripts exist, scan them alongside the entry file (see `references/contracts.md`) for: workflow/round routing leaked into `REVIEW.md`; `WORKFLOW.md` conflating fast preview iterations with PR/merge gates or queueing authorized pure ops/secret unblocking behind code-review chains; open-ended `>= 3`-round review loops without Scope Freeze; `REVIEW.md` missing a real-incident `BLOCKER` floor, non-`BLOCKER` mute list (test-purity / multi-fault rare hypotheticals), or `SIMPLIFY.md` subtraction exit; or subtraction/mute rules that fight `AGENTS.md` invariants.
5. **Link & contract integrity**: Verify every relative path, anchor, and command mentioned in the entry file actually exists on disk. Check whether high-stakes contracts (e.g. `REVIEW.md`, deploy runbooks, privacy boundaries) are reachable in one hop.
6. **Compaction survival**: If a long session compacts mid-run, will the entry file alone steer the agent back to the right dispatch/review/safety gates, or are critical gotchas buried at the bottom (truncation zone) or hidden behind vague links?

## 3. Output shape

Return one compact diagnostic report — no rewrites pasted inline:

- **Summary line**: file(s) audited (noting symlinks), `lines / bytes`, truncation risk (`none` / `near` / `truncating`), and overall grade (`healthy` / `needs-trim` / `bloated` / `unconfigured`).
- **Findings** (ranked high → low, at most 8 items): each with `file:line`, axis, why it hurts, and suggested bucket (`keep` / `route` / `move to <path>` / `scaffold` / `delete`).
- **Projected win**: estimated before → after line/byte reduction (or minimal scaffold footprint if unconfigured).
- **Next step**: ask whether to run `/adlc-doctor deep` (or `/adlc-doctor init`, or apply only specific cuts); if multi-module source directories also show junk-drawer sprawl or missing import-boundary guards, note `/arch-doctor` as a separate optional follow-up.
