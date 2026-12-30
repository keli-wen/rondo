---
name: adlc-doctor
description: Diagnose, scaffold, refactor, and unhobble a repository's Agentic Development Lifecycle (ADLC) foundation — always-on instructions (AGENTS.md, CLAUDE.md, GEMINI.md) and sibling contracts (contexts/, WORKFLOW.md, verify/, REVIEW.md). Use for /adlc-doctor, "diagnose this repo for ADLC", "make this repo agent-native", "scaffold ADLC", "lint AGENTS.md", "audit CLAUDE.md", "prune bloated or outdated rules", or after a major model upgrade to retire no-op guidance.
metadata:
  short-description: Diagnose, scaffold, refactor & unhobble ADLC setup
---

# adlc-doctor

Build, maintain, and **actively prune** the repository's ADLC instruction and contract layer (`AGENTS.md`, `contexts/`, `WORKFLOW.md`, `verify/`, `REVIEW.md`). Keep instruction hygiene and unhobbling here; for source-tree module topology, import boundaries, SSOT drift, and dead-code cleanup inside `src/`, use `/arch-doctor`.

Every line in an always-on entry file (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, always-on rules) pays rent on every turn of every session — and if the file crosses a harness's injection cap, the bottom gets silently truncated. Keep only what applies to nearly every turn at the entry; route domain specs, workflow routing, verification menus, and review calibration by scenario, and **retire rules as soon as code, checks, or stronger models make them unnecessary**.

**Language**: chat replies mirror the user; edits to repo files keep the repo's documentation language.

## Two-step workflow: diagnose first, then transform

Read the matching reference **before** acting, not after:

- **Step 1 — Diagnose (`lite`, `references/lite.md`)**: default for `/adlc-doctor`, quick health checks, or pre-PR hygiene. Pure read-only diagnosis: scores size and truncation risk, flags always-on bloat, hidden wrapper hacks, broken links, stale or conflicting rules, **no-op prose (rules models already follow by default or linters/types already enforce)**, and cross-contract clashes per `references/contracts.md`. If the repo has no setup yet, reports readiness gaps and offers **Init**. Never edits files unless asked.
- **Step 2A — Scaffold (`init`, `references/scaffold.md` + `references/contracts.md`)**: when a repo has little or no ADLC setup yet (`/adlc-doctor init`, "scaffold ADLC", "make this repo agent-native"). Surveys the repo first, proposes only the proportional scaffolds its real risk surface earns, confirms before writing, and verifies every link and budget constraint.
- **Step 2B — Refactor & Unhobble (`deep`, `references/deep.md` + `references/contracts.md`)**: when instructions feel bloated, stale, or over-constraining after a model upgrade (`/adlc-doctor deep`, "refactor CLAUDE.md", "prune outdated rules"). Fans out parallel read-only auditors (`Explore`/`Review` mode), migrates detailed specs to single canonical owners (per `/distill` placement rules), **deletes demonstrably dead, code-enforced, or no-op prose** (treating net always-on byte reduction as a primary outcome; offering targeted A/B checks when a rule's value is contested), and verifies zero broken links or dropped active invariants in a fresh verifier context.

If the user does not specify a mode, always run **Step 1 (`lite`)** first and propose **Init** or **Deep** with a concrete plan.

## Rules

- **Own instruction & contract deletion (anti-sediment)**: adding rules feels safe and deleting feels risky, so instructions silently bloat unless pruned. Explicitly hunt and propose deleting: (1) prose duplicating what code, types, linters, or tests already enforce; (2) generic engineering platitudes that could appear unchanged in any repo; (3) obsolete workarounds or micromanagement that stronger frontier models no longer need. Never delete silently — list every proposed deletion with its reason.
- **Scaffolds and diagnosis, never hidden hacks**: every contract must be a plain, auditable, versioned file with one clear owner. Flag and retire hidden prompt tricks and repo-specific `<repo>-dev` catch-all router wrappers.
- **Lossless for active constraints**: every active, non-mechanical constraint, exception, or gotcha keeps one reachable canonical home (`contexts/`, `docs/`, or root ADLC contract) with a concise scenario pointer.
- **One fact, one home**: before creating a new context doc or contract, check whether an owner already exists; update or link the existing owner instead of duplicating it.
- **Respect symlinks**: when `AGENTS.md -> CLAUDE.md` (or vice versa), audit once, edit the real target, and never break the symlink.
- **Judgment over micromanagement**: flag rules and brittle scripts that over-specify how frontier models should think, or replace instruction + in-context learning with fragile regex routers, hand-maintained test-file inventories, or filename/line-count ratchets.
- **No unsolicited git actions**: do not commit or push; leave version control to the user.
- **Dependency direction**: Layer 1 skill; may use `/fan-out` (for deep parallel audits); never invokes user-facing mode skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
