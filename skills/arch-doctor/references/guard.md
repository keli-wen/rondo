# arch-doctor: guard (lightweight check + heuristic guidance)

Read this when installing durable architectural guardrails that stop structural entropy, junk-drawer growth, and reverse imports **without bloating always-on context or forcing immediate mass file moves**.

## 1. Three-part lightweight design (zero always-on token tax)

Prose folder rules inside `AGENTS.md` either burn tokens every turn or decay within weeks. Split protection across three lightweight pieces that reinforce each other:

1. **Concise Placement & SSOT Heuristics in `SIMPLIFY.md` (or `< 50`-line `contexts/architecture.md`)**:
   - Add at most 3–4 qualitative rules for coders and pre-PR simplifiers (who already read `SIMPLIFY.md`), stating explicit **applicability boundaries**:
     - **Domain-free `lib/` (`platform/`)**: generic infra/utility folders hold only domain-agnostic primitives; any file referencing business entities, domain tables, or product workflows belongs in its domain directory.
     - **Thin entrypoints, one-way arrows**: `routes/`, `pages/`, and Worker/CLI entrypoints adapt I/O and compose domain modules; domain and infra layers never import upward into entrypoints.
     - **Single-source reuse (SSOT)**: shared normalization, status derivation, formatting, and canonical UI primitives live in one owner (`shared/` or the owning domain); delete parallel local copies rather than syncing two implementations.
     - **Split before feeding accretion monoliths**: when adding a distinct new capability (new provider adapter, queue stage, or sub-panel) to an already multi-responsibility monolith, extract a cohesive sibling module in the same domain instead of appending another 400 lines (*boundary: keep short inline logic inline; do not rename untouched files for style*).
   - If the repo has `>= 3` packages or `>= 5` domains, record the canonical 1-page domain vocabulary map via `/to-ctx` (e.g., `contexts/project/architecture.md`) and add a one-line pointer from `AGENTS.md` / `SIMPLIFY.md`.

2. **Fast Deterministic Boundary Check (`< 200 ms`, AST/import scan)**:
   - Extend the repo's existing layout check (e.g., `verify/runner/check-layout.*`) or add one zero-dependency script wired into `verify`:
     - Enforce **objective graph & root invariants only**:
       1. Package DAG direction (e.g., `frontend -> shared <- backend`; production `src/` never imports `verify/` or `experimental/`).
       2. Layer DAG direction (`platform/lib` never imports business domains; domains never import `routes/` / `pages/` / `entries/`).
       3. Root/bucket discipline (prevent new uncategorized files dumped at `shared/src/` root or domain-coupled files dropped into `lib/`).
     - **Never** encode brittle file-line caps (e.g., `max 600 lines`) or naive filename regexes in the script.

3. **Self-Explaining Failure Output (Just-in-Time Guidance)**:
   - Every violation printed by the check **must** include the broken rule and the exact placement heuristic so an agent fixes it autonomously on the next turn:
     ```text
     ✗ [ARCH-UPWARD-IMPORT] backend/src/discovery/adoption.ts -> ../routes/review
       Rule: Domain modules must not import HTTP route entrypoints (routes/*).
       Fix:  Keep routes/* thin; extract shared business logic into the owning domain module and let both the route and sibling domain import it downward.
       See:  SIMPLIFY.md §Module Placement & Cohesion
     ```

## 2. Baseline-tolerant rollout (`legacyAllowlist` when branches are active)

If the repo already has legacy violations and the user is **not** running a full `align` wave right now:

1. Record existing legacy edges/files in a small, explicit `LEGACY_ALLOWLIST` `Set` inside the check script.
2. Make the allowlist **ratchet downward only**:
   - Any **new** violation fails `verify` immediately with the self-explaining fix message.
   - Any allowlisted entry whose violation no longer exists fails with a 1-line hint telling the author to delete the stale allowlist entry, locking in cleanup permanently.
3. Run the repo's `verify` gate to prove the guard executes in `< 200 ms` and passes cleanly today.

## 3. Handoff & verification

Before finishing `guard`:
1. Trigger one synthetic violation in memory or via a dry check (or unit test) to verify the failure message is clear and actionable, then ensure the workspace is clean.
2. Run the repo's fast verification command (`verify` + doc link checks) to confirm green status.
3. Summarize the enforced invariants, where heuristics live, and the exact count of baseline-allowlisted legacy items (if any).
