# arch-doctor: align (staged, conflict-safe structural refactoring)

Read this — together with `references/guard.md` — when executing structural cleanup, SSOT consolidation, dead-code removal, and monolith decomposition across a slice or an entire repository.

## 1. Lock target map & wave separation before touching code

Never mix dead-code deletion, mass file moves, SSOT logic unification, and monolith splitting inside a single giant diff. Separate work along **orthogonal verification axes** so every wave is easy to review, trivially bisectable, and behavior-preserving:

- **Wave 0 — Guard & Target Map (`guard` foundation)**:
  - Write the concise target domain vocabulary & dependency rules (`contexts/` architecture map + `SIMPLIFY.md` heuristics + `check-layout` script) so every subsequent worker shares one unambiguous target tree.
- **Wave 1 — Dead Code & Legacy Remnant Pruning (`Delete First`)**:
  - Delete verified 0-caller files, unused exports, retired model/provider adapters, orphaned scripts, and redundant pass-through wrappers **before** moving folders (never waste effort relocating dead code).
  - **Hard safety check**: grep dynamic imports, framework conventions, bundler configs (`wrangler*`, `vite*`, `tsconfig*`, CI workflows), and verify zero removal of backward-compatible parsers for persisted historical DB/JSON records.
- **Wave 2 — Pure Topology Alignment (`Move != Rewrite`)**:
  - Relocate files into the target domain/layer structure (`git mv` + deterministic AST/compiler import path rewrites) with **zero behavioral or algorithmic edits**.
  - Update bundler/entrypoint configs, lazy-route chunk boundaries, and `.git-blame-ignore-revs` (when moving large files purely mechanically).
  - Empty or shrink the `check-layout` `LEGACY_ALLOWLIST` as reverse imports and junk-drawer files are resolved.
- **Wave 3 — SSOT Consolidation & Accretion Monolith Decomposition**:
  - Now that directories are settled, fan out across **disjoint domains** (via `/fan-out` `implement` playbook when independent):
    1. **SSOT collapse**: replace parallel normalizers, status registries, formatters, query helpers, and duplicate UI components with the single canonical owner (`shared/` or owning domain), adding contract tests where drift previously caused bugs (e.g., status-enum vs. counter parity).
    2. **Monolith decomposition**: split multi-responsibility 2k–6k line files along **natural change axes** (e.g., transport vs. state machine vs. query/adapter sub-modules), keeping public module exports compatible for callers or updating call sites cleanly within the domain.

## 2. Concurrency & blast-radius discipline

1. **Check active branches before Wave 2**:
   - If multiple feature branches/PRs are open, either restrict `align` to an isolated domain slice nobody else touches, or stop after Wave 0 (`guard`) until a clean merge window opens.
   - In a **clean release window** (`0` open conflicting PRs, dedicated `release/*` or integration branch), run Waves 0 → 1 → 2 sequentially first (fast, compiler-verified), then fan out Wave 3 across independent domains in parallel worktrees!
2. **Preserve external & runtime contracts**:
   - HTTP paths, wire schemas, persisted database column semantics (e.g., D1/SQL), platform class export bindings (e.g., Durable Objects / Workflows), and client bundle budgets must remain 100% intact unless an explicit migration plan says otherwise.

## 3. Fresh-context verification per wave

Never declare an `align` wave done on `tsc` alone:
1. Run full static typecheck, linter, **the upgraded boundary guard (`check-layout`)**, and production bundle build (verifying lazy chunk budgets and deployment `--dry-run` bindings).
2. Run targeted unit/integration suites for every touched domain (plus isolated smoke/CUJ checks when frontend routes, lazy boundaries, or entrypoint wiring moved).
3. For large SSOT or monolith-decomposition PRs, run a **fresh-context read-only review** checking strictly for accidental behavior drift, dropped historical-data compatibility branches, broken platform class exports, or leftover dead shims.
