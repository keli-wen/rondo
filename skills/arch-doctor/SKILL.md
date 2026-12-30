---
name: arch-doctor
description: Heuristic, scale-adaptive codebase architecture diagnosis, lightweight boundary guards, dead-code/wrapper deletion, SSOT cleanup, and conflict-safe modular refactoring. Use for /arch-doctor, "audit codebase structure", "clean up src layout", "fix messy folders", "untangle imports", "find SSOT violations and dead code", or when lib/utils turns into a junk drawer, layers blur, or monolith files accumulate unrelated responsibilities.
metadata:
  short-description: Heuristic codebase structure, deletion & boundary doctor
---

# arch-doctor

Keep source trees legible, single-sourced, and free of dead weight at **any repository scale** — without imposing rigid textbook templates, ceremonial wrapper layers, or brittle line-count ratchets. While `/adlc-doctor` governs agent instructions and ADLC contracts (`AGENTS.md`, `WORKFLOW.md`, `REVIEW.md`), `/arch-doctor` governs **physical module topology, import direction, SSOT consolidation, and codebase deletion** inside the source tree itself.

**Language**: chat replies mirror the user; edits to repo files and guard messages keep the repo's language.

## Adaptive workflow: survey hotspots first, then guard or align

Read the matching reference **before** acting, not after:

- **Step 1 — Heuristic Diagnosis (`lite`, `references/lite.md`)**: default for `/arch-doctor` or structural health checks. **Survey, not rescue**: starts from recent `git log` hotspots so effort focuses on areas actively changing, infers the repo's native idioms and scale, runs the **1-Guess Placement Test** and **Deletion Test** (single-caller wrappers, dead exports, redundant adapters), and checks 5 qualitative smells. Returns a proportional prescription — including `healthy (stay flat)` on small repos. Never edits files or proposes speculative new interfaces until the user picks a target.
- **Step 2A — Lightweight Guard & Heuristics (`guard`, `references/guard.md`)**: stop structural drift with **zero source-file moves** (`/arch-doctor guard`, or when parallel feature branches are active). Adds concise placement/SSOT heuristics to `SIMPLIFY.md` (or a compact architecture context doc) and wires a fast static import-boundary check whose **failure output teaches the exact placement fix** — optionally baseline-allowlisting legacy debt so CI stays green immediately.
- **Step 2B — Staged Structural Alignment (`align`, `references/align.md`)**: execute clean repository-wide or slice-scoped refactoring (`/arch-doctor align`, or when a clean release window opens). Always **subtract before you add**, separating waves strictly by change axis: **(1) delete verified dead code and pass-through wrappers**, **(2) pure `git mv` topology alignment (`Move != Rewrite`)**, and **(3) SSOT consolidation & monolith decomposition**, verified in a fresh context.

If the user does not specify a mode, always run **Step 1 (`lite`)** first and propose the lightest earned next step (`none`, `guard`, or `align`).

## Rules

- **Own codebase deletion (`subtract before you add`)**: actively surface 0-caller files, retired providers/adapters, single-caller pass-through wrappers, and parallel clones for deletion before building new structure on top. **Protect persisted compatibility**: preserve backward-compatible readers/parsers for historical persisted records (DB JSON, events, wire formats).
- **Infer, never force alien templates**: align around the repository's existing language idioms and domain vocabulary; never force Clean/Hexagonal 5-layer ceremony onto a lean codebase or add folders to a tiny repo that belongs flat.
- **Smells over mechanical quotas**: judge module health by coupling, change-axis cohesion, reader load (indirection layers and hidden mutable state), and placement predictability — **never** install brittle file-length caps or filename regex ratchets. Distinguish cohesive long files (schemas, declarative tables, parsers) from multi-responsibility accretion monoliths.
- **Zero always-on bloat, teach on failure**: keep placement rules concise inside `SIMPLIFY.md` or on-demand `contexts/`, and put actionable remediation hints directly inside the boundary check's failure stdout so compliant runs pay zero prompt tokens.
- **Match rollout to branch concurrency**: never propose repo-wide `git mv` waves across active parallel feature branches without flagging rebase blast radius; use baseline-tolerant `guard` when branches are hot, and full `align` waves in clean windows.
- **No unsolicited git or destructive actions**: confirm scope before deleting or moving files; leave commits/pushes to the user's workflow unless explicitly authorized.
- **Dependency direction**: Layer 1 skill; may use `/fan-out` (for parallel multi-package audits or disjoint domain refactors); never invokes user-facing mode skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
