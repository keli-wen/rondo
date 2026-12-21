---
name: adlc-doctor
description: Diagnose, scaffold, and losslessly refactor a repository's Agentic Development Lifecycle (ADLC) foundation — always-on instructions (AGENTS.md, CLAUDE.md, GEMINI.md) and sibling contracts (contexts/, WORKFLOW.md, verify/, REVIEW.md). Use for /adlc-doctor, "diagnose this repo for ADLC", "make this repo agent-native", "scaffold ADLC", "lint AGENTS.md", "audit CLAUDE.md", or when always-on instructions feel bloated, stale, or contradictory. Works in two steps: diagnose read-only first (lite), then proportionally scaffold (init) or losslessly refactor (deep).
metadata:
  short-description: Diagnose, scaffold, and align ADLC repo setup
---

# adlc-doctor

Build and maintain the **Repo Setup governance foundation** that makes agent execution reliable. Execution skills (`/ctx-grill`, `/fan-out`, `/long-horizon`) only pay off on top of a well-organized, agent-native repository — and a stronger repository setup is where real cross-run improvement lives. Keep instruction and contract hygiene here; for source-tree module topology, import boundaries, SSOT drift, and dead-code cleanup inside `src/`, suggest `/arch-doctor`.

Every line in an always-on entry file (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, always-on rules) pays rent on every turn of every session — and if the file crosses a harness's injection cap, the bottom gets silently truncated (often wiping out runtime gotchas first). Keep only what applies to *nearly every turn* at the entry; place domain specs, workflow routing, verification menus, and review calibration in their own canonical homes and route to them by scenario.

**Language**: chat replies mirror the user; edits to repo files keep the repo's documentation language.

## Two-step workflow: diagnose first, then transform

Read the matching reference **before** acting, not after:

- **Step 1 — Diagnose (`lite`, `references/lite.md`)**: default for `/adlc-doctor`, quick health checks, or pre-PR hygiene. Pure read-only diagnosis: scores size and truncation risk, flags always-on bloat, hidden prompt hacks or repo-specific catch-all router skills, broken links, stale or conflicting instructions (including cross-contract clashes and review ping-pong traps per `references/contracts.md`), and flat routing tables. If the repo has no setup yet, diagnoses its ADLC readiness gaps and recommends **Init**. Never edits files unless the user asks.
- **Step 2A — Scaffold (`init`, `references/scaffold.md` + `references/contracts.md`)**: when a repo has little or no ADLC setup yet (`/adlc-doctor init`, "scaffold ADLC", "make this repo agent-native"). Surveys the repo first, proposes only the proportional scaffolds its complexity and risk surface earn, confirms before writing, and verifies every link and budget constraint.
- **Step 2B — Refactor (`deep`, `references/deep.md` + `references/contracts.md`)**: when a repo already has bloated or conflicting instructions (`/adlc-doctor deep`, "refactor CLAUDE.md", "apply progressive disclosure", or "fix it" after a lite scan). Multi-agent lossless refactor: fans out parallel read-only auditors across entry routing, ADLC contract coherence (`AGENTS.md` / `WORKFLOW.md` / `REVIEW.md` / optional `DESIGN.md` & `SIMPLIFY.md` / executable flows), and the `verify/` harness, migrates detailed specs into durable `contexts/` (following `/to-ctx` placement rules), and verifies zero dropped rules or broken links in a fresh verifier context.

If the user does not specify a mode, always run **Step 1 (`lite`)** first and propose **Init** or **Deep** with a concrete plan.

## Rules

- **Scaffolds and diagnosis, never hidden hacks**: every contract must be a plain, auditable, versioned file with one clear owner. Flag and retire hidden prompt tricks, unenforced prose duplicating linters, and repo-specific `<repo>-dev` catch-all router wrappers.
- **Lossless by default**: never silently drop an active constraint, exception, or gotcha. Migrate it to its single canonical home (`contexts/`, `docs/`, root ADLC contracts, or a reusable capability skill) and leave a one-line scenario pointer. Only delete instructions that are demonstrably dead, superseded, or unenforced — and list every deletion explicitly.
- **One fact, one home**: before creating a new context doc or contract, check whether an owner already exists; update or link the existing owner instead of duplicating it.
- **Respect symlinks**: when `AGENTS.md -> CLAUDE.md` (or vice versa), audit once, edit the real target, and never break the symlink.
- **Group routes by how work starts**: split scenario pointers into clean clusters (domain/modules, dev & review workflow, debugging & ops, external tools & docs) rather than one coupled catch-all table.
- **Judgment over micromanagement**: flag rules and brittle scripts that over-specify how frontier models should think, contradict actual repo practice, duplicate what linters/schemas already enforce, or try to replace instruction + in-context learning with fragile regex routers, hand-maintained test-file inventories, or filename/line-count ratchets.
- **No unsolicited git actions**: do not commit or push; leave version control to the user.
- **Dependency direction**: may use `/fan-out` (for deep parallel audits) and align with `/to-ctx` placement rules; never invokes user-facing skills.
