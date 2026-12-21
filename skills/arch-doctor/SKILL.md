---
name: arch-doctor
description: Heuristic, scale-adaptive codebase architecture diagnosis, lightweight boundary guards, SSOT/dead-code cleanup, and conflict-safe modular refactoring. Use for /arch-doctor, "audit codebase structure", "clean up src layout", "fix messy folders", "untangle imports", "find SSOT violations and dead code", or when lib/utils turns into a junk drawer, layers blur, or monolith files accumulate unrelated responsibilities. Works in steps: read-only heuristic diagnosis first (lite), then lightweight self-explaining guard + heuristics (guard) or staged structural alignment (align).
metadata:
  short-description: Heuristic codebase structure, SSOT & boundary doctor
---

# arch-doctor

Keep source trees legible, predictable, and single-sourced at **any repository scale** — without imposing rigid textbook templates, ceremonial wrapper layers, or brittle line-count ratchets. While `/adlc-doctor` governs agent instructions and ADLC contracts (`AGENTS.md`, `WORKFLOW.md`, `REVIEW.md`), `/arch-doctor` governs **physical module topology, import direction, SSOT consolidation, and dead-code hygiene** inside the codebase itself.

**Language**: chat replies mirror the user; edits to repo files and guard messages keep the repo's language.

## Adaptive workflow: diagnose first, then guard or align

Read the matching reference **before** acting, not after:

- **Step 1 — Heuristic Diagnosis (`lite`, `references/lite.md`)**: default for `/arch-doctor` or structural health checks. Pure read-only scan that infers the repo's native idioms and scale first, runs the **1-Guess Placement Test**, and checks 5 qualitative smells (axis collision, junk-drawer gravity, inverted/tangled dependency arrows, anti-SSOT duplication & dead code, and multi-axis accretion monoliths). Returns a proportional prescription — including `healthy (stay flat)` on small repos where extra folders would be overengineering.
- **Step 2A — Lightweight Guard & Heuristics (`guard`, `references/guard.md`)**: stop structural drift in minutes with **zero source-file moves** (`/arch-doctor guard`, or when parallel feature branches are active). Adds 3–4 placement/SSOT heuristics to `SIMPLIFY.md` (or a compact architecture context doc) and wires a fast (`< 200 ms`) static import-boundary check whose **failure output teaches the exact placement fix** — optionally baseline-allowlisting legacy debt so CI stays green immediately.
- **Step 2B — Staged Structural Alignment (`align`, `references/align.md`)**: execute clean repository-wide or slice-scoped refactoring (`/arch-doctor align`, or when a clean release window opens). Separates waves strictly by change axis: **(1) prune verified dead code**, **(2) pure `git mv` topology alignment (`Move != Rewrite`)**, and **(3) SSOT consolidation & monolith decomposition**, verified in a fresh context.

If the user does not specify a mode, always run **Step 1 (`lite`)** first and propose the lightest earned next step (`none`, `guard`, or `align`).

## Rules

- **Infer, never force alien templates**: align around the repository's existing language idioms and domain vocabulary; never force Clean/Hexagonal 5-layer ceremony onto a lean codebase or add folders to a tiny repo that belongs flat.
- **Smells over mechanical quotas**: judge module health by coupling, change-axis cohesion, and placement predictability — **never** install brittle file-length caps or filename regex ratchets that pressure agents into shattering cohesive files. Distinguish cohesive long files (schemas, declarative tables, parsers) from multi-responsibility accretion monoliths.
- **Zero always-on bloat, teach on failure**: keep placement rules concise inside `SIMPLIFY.md` or on-demand `contexts/`, and put actionable remediation hints directly inside the boundary check's failure stdout so compliant runs pay zero prompt tokens.
- **Protect persisted compatibility when pruning**: delete 0-caller dead files, retired providers, and duplicate helpers aggressively, **except** backward-compatible readers/parsers for historical persisted records (DB JSON, events, wire formats).
- **Match rollout to branch concurrency**: never propose repo-wide `git mv` waves across active parallel feature branches without flagging rebase blast radius; use baseline-tolerant `guard` when branches are hot, and full `align` waves in clean windows.
- **No unsolicited git or destructive actions**: confirm scope before deleting or moving files; leave commits/pushes to the user's workflow unless explicitly authorized.
- **Dependency direction**: may use `/fan-out` (for parallel multi-package audits or disjoint domain refactors) and `/to-ctx` (for filing durable architecture maps); never invokes user-facing mode skills.
