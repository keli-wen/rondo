# Rondo Two-Layer ADLC Architecture

Durable architectural thesis for `keli-wen/rondo`.

## 1. Core vision: two layers, and Setup comes first

Execution skills are abundant across the agent ecosystem — loops, multi-agent dispatch, plan grilling, coding workflows. In real repositories, execution skills degrade or spin in circles unless the repository underneath them is clean, legible, and contract-driven.

**Execution only pays off on top of a well-organized, agent-native repository.** Even more importantly, **a stronger repository setup is the real engine of ADLC and cross-run self-improvement** — not isolated prompt tricks or execution wrappers.

In music, a rondo (`A → B → A' → C → A''`) returns to its main theme (`A`) after each contrasting episode (`B`, `C`), carrying what changed in between. Rondo maps directly onto that two-layer structure:

1. **Layer 1 · Repo Setup & Foundation (`Theme A` — Primary)**:
   Build, diagnose, scaffold, and continuously strengthen the repository itself (`AGENTS.md`, `contexts/`, `WORKFLOW.md`, `verify/`, `REVIEW.md`).
   - **`/adlc-doctor`** — Works in two steps: diagnose read-only first (`lite`), then proportionally scaffold an unconfigured repo (`init`) or losslessly align bloated/conflicting contracts (`deep`).
   - **`/to-ctx`** — Compounds verified decisions, domain specs, and lessons back into their single canonical owner (`contexts/` or root contracts), turning `A` into a stronger `A'`.
2. **Layer 2 · Execution & Delivery (`Episodes B, C` — Runs on top of `A`)**:
   Research, grill plans, dispatch parallel work, and run multi-hour verified goals on top of the Layer 1 foundation.
   - **`/ctx-research`** — Deep research grounded in the repo's existing contracts and `contexts/`.
   - **`/ctx-grill`** — Context-aware plan interrogation that cites what the repo already settled and stops at diminishing returns.
   - **`/fan-out`** — Coupling-aware multi-agent dispatch (`research`, `implement`, `review` playbooks) honoring `WORKFLOW.md`, `REVIEW.md`, and single verification budgets.
   - **`/long-horizon`** — Spec-gated autonomous execution with a DAG ledger, authorization envelope, three-layer model policy, live board, and archived trajectory.
   - **`/handoff`** — Minimal-sufficient task transfer across sessions, agents, or compactions by reference rather than duplication.
3. **Human Attention Protocol (Wraps Layer 2)**:
   - **`/lowband`** — Standing mode that shifts information digestion to the agent while keeping the authorization boundary fixed.
   - **`/readout`** — Sentence-level clarity standard (one claim per sentence, action in verb, uncertainty bound to claim); works both as a mode and pasted into `AGENTS.md`.
   - **`/just-ask`** — One-shot read-only answer turn; investigates thoroughly and touches nothing.

## 2. Scaffolds and diagnostics, never hidden hacks

Rondo transforms repositories through transparent, additive engineering artifacts:

- **Explicit scaffolds**: plain, version-controlled Markdown contracts and runnable verification scripts where every decision has one clear owner.
- **Non-invasive diagnostics**: read-only health checks (`/adlc-doctor` lite) and proportional opt-in scaffolding (`init`) rather than forced templates.
- **Zero hidden hacks**: no secret prompt-injection tricks, no catch-all `<repo>-dev` router skills burying rules behind 3–4 hops of indirection, no ceremonial boilerplate files, and no harness lock-in.

## 3. Five orthogonal repository functions (not five mandatory files)

Defined canonically in [`skills/adlc-doctor/references/contracts.md`](../skills/adlc-doctor/references/contracts.md):

1. **Behavior & invariants** → `AGENTS.md` + `contexts/`
2. **Tiered verification & review routing** → `WORKFLOW.md` + executable flows
3. **Reproducible evidence & isolated harnesses** → `verify/` + `verify/README.md`
4. **Diff adjudication & subtraction** → `REVIEW.md` (+ optional `SIMPLIFY.md`)
5. **User-facing UI style** → `DESIGN.md` *(optional)*

Precedence when rules interact:
`AGENTS.md > verify/ > REVIEW.md > DESIGN.md > SIMPLIFY.md`

Split a function into its own root file only when it has a distinct reader, trigger condition, or update cadence.

## 4. Roadmap boundary

- **Live today**: Repo Setup diagnosis, proportional scaffolding, lossless contract convergence (`/adlc-doctor`), canonical compounding (`/to-ctx`), Execution on top of that setup (`/ctx-research`, `/ctx-grill`, `/fan-out`, `/long-horizon`, `/handoff`), attention protocols (`/lowband`, `/readout`, `/just-ask`), and trajectory recording (`.long-horizon/<goal-slug>/events.jsonl`).
- **Planned next (not yet shipped)**: an offline trajectory-consolidation ("dreaming") skill that reads archived `.long-horizon/` runs between episodes and proposes evidence-backed, human-reviewed upgrades back into Layer 1 (`AGENTS.md`, `contexts/`, `verify/`, `REVIEW.md`). Keep future items clearly labeled as TODO rather than claiming live RSI.
