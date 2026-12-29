# arch-doctor: lite (heuristic read-only diagnosis)

Read this for a fast, scale-adaptive read-only diagnosis of a codebase's module structure, dependency graph, SSOT health, and dead weight. Do not edit, move, or delete files in `lite` mode.

## 1. Infer scale, stack & concurrency before judging

Inspect the repo's shape first so prescriptions fit its actual size and workflow:

1. **Scale, stack & active hotspots**: file/LOC count per package, language/runtime boundaries, existing directory conventions, and recent `git log --stat` churn hotspots so diagnosis prioritizes modules that are actively changing rather than untouched cold code.
2. **Branch concurrency**: check open PRs or active worktrees (`git worktree list`, `git branch`) so any follow-up recommendation accounts for merge-conflict blast radius.
3. **Existing guards**: check linters, TypeScript project references, and `verify/` layout scripts to see what is already enforced mechanically vs. left to convention.

Apply the **1-Guess Placement Test**: *Given a new feature or helper in this repo, can a clean-session human or agent predict its single canonical home on the first guess without debating between two competing folders?*

- On a **tiny repo (`< 15–20` source files, CLI, script, or skill pack)**, a flat layout usually passes this test immediately. If only minor entrypoint-vs-pure-logic tangling exists, report `healthy (stay flat)` and warn **against** adding premature subdirectories.
- On a **large multi-package repo**, load `/fan-out` (`research` playbook) across disjoint packages (`backend`, `frontend`, `shared`, `verify`) so every finding cites exact files and import edges rather than surface guesses.

## 2. Scan across 5 qualitative smells (signal, never line-count quotas)

Back every finding with concrete paths, import edges, or symbol examples:

1. **Axis Collision (Placement Ambiguity)**:
   - Top-level `src/` mixes technical layers (`routes/`, `services/`, `lib/`, `helpers/`) with partial domain folders (`billing/`, `outreach/`) so some domains lack a home while others span four directories.
   - Routing or UI directories mix dozens of flat root files alongside nested domain subfolders (`pages/*.tsx` + `pages/admin/*`), or scatter multiple runtime entrypoints unevenly across root and nested folders.
2. **Junk-Drawer Gravity (`lib/`, `utils/`, `common/`, `helpers/`)**:
   - Generic utility buckets quietly accumulate domain nouns, database table queries, stateful workflows, or multi-thousand-line business pipelines instead of pure domain-agnostic primitives.
3. **Inverted or Tangled Dependency Arrows**:
   - Extract the actual directory-level import graph. Flag **upward leaks** (domain or infra modules importing `routes/*`, `pages/*`, or CLI/Worker entrypoints), **infra contamination** (`platform/` or `lib/` importing business domains), and **tight cross-domain cycles** reaching into another domain's private internals.
4. **Anti-SSOT Drift & Dead Weight**:
   - **Parallel implementations**: logic duplicated across `shared` ↔ `backend` ↔ `frontend` or across sibling modules (duplicate normalizers, status/enum mappers, date/money/unit formatters, permission checks, or parallel UI pagination/card/modal primitives when a canonical component already exists).
   - **Dead code & legacy remnants (apply the Deletion Test)**: 0-caller files, unused exports, pass-through re-export shims, single-caller wrappers that add indirection without isolating real variation, retired provider/model adapters, orphaned offline scripts, or superseded `v1`/`v2` prompt/type files. **Crucial boundary**: separate true 0-caller dead code from backward-compatible parsers for persisted historical DB/event payloads, which must be preserved.
5. **Accretion Monoliths (vs. Cohesive Long Files)**:
   - Flag multi-thousand-line files **only when they bundle multiple orthogonal change axes** (e.g., HTTP parsing + SQL assembly + external API orchestration + retry state machine in one file) where unrelated tasks repeatedly collide. Explicitly exempt cohesive single-axis files (declarative schemas, migration catalogs, lookup tables, self-contained parsers).

## 3. Output shape & proportional prescription ladder

Return one crisp diagnostic report tailored to repo maturity:

- **Summary line**: repo scale, active concurrency risk (`clean window` vs `active branches`), primary grouping axis inferred, and overall grade (`healthy (stay flat)` / `mild-drift` / `entangled` / `high-entropy`).
- **Top findings** (prioritized by leverage, grouped into Topology / Reverse Edges / Anti-SSOT / Safe Deletions / Accretion Monoliths).
- **Proportional next step** (pick the lightest rung the repo earns):
  - **Rung 0 — Stay Flat (`0` files)**: repo is small and legible; do nothing.
  - **Rung 1 — Heuristics Only**: add 3–5 lines of placement & SSOT rules to `AGENTS.md` directory notes or `SIMPLIFY.md`.
  - **Rung 2 — Stop-the-Bleed Guard (`/arch-doctor guard`)**: 5-minute zero-move setup (heuristics + fast self-explaining boundary check with optional legacy allowlist) — default whenever parallel branches are active.
  - **Rung 3 — Full or Sliced Alignment (`/arch-doctor align`)**: staged `Delete → Pure Move → SSOT & Split` waves — recommended when in a clean release window or targeting a specific high-churn subsystem.
