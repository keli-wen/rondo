# Rondo Two-Layer ADLC Architecture

Durable architectural thesis for `keli-wen/rondo`.

## 1. How repo setup supports execution

Rondo uses **Agentic Development Lifecycle (ADLC)** for the process of delivering software with agents. People set intent, authority, and acceptance criteria. Agents implement changes and provide evidence. Review and production outcomes can change how the next task starts.

Rondo focuses on the repository's part of that lifecycle. The **scaffold** is the set of project-owned interfaces, constraints, checks, and review criteria that a new contributor can use without a previous conversation. The **skills** help agents discover, use, and maintain it. Teams can adopt the patterns directly from this repository. Installing the skills leaves the design of the target project to its maintainers.

The two layers interact over time. A musical rondo returns to its theme after each episode (`A → B → A′ → C → A″`). A task (`B`) starts from the current repo (`A`). If it exposes a recurring problem, the next task (`C`) can start from a better repo (`A′`). A smaller interface or one fewer stale instruction can be the improvement.

1. **Layer 1 · Repo Setup & Foundation (`Theme A` — Primary)**:
   Build, diagnose, scaffold, and continuously strengthen the repository itself (`AGENTS.md`, `contexts/`, `WORKFLOW.md`, module boundaries, `verify/`, `REVIEW.md`).
   - **`/adlc-doctor`** — Works in two steps: diagnose read-only first (`lite`), then proportionally scaffold an unconfigured repo (`init`) or losslessly align bloated/conflicting contracts (`deep`).
   - **`/arch-doctor`** — Scale-adaptive heuristic codebase doctor: read-only topology, reverse-import, SSOT, and dead-code diagnosis (`lite`), 5-minute self-explaining boundary guards (`guard`), and conflict-safe modular refactoring (`align`).
   - **`/automation`** — Designs new recurring automations from an intention or refines noisy, unhelpful existing ones around silence rules, permission boundaries, and `/handback` decision output.
   - **`/to-adlc`** — Turns a pile of scan findings, audit reports, PR review comments, or bug backlogs into a small set of high-level Issues by checking the repo's context foundation, filtering noise, diagnosing context recall gaps and redundancies, and proposing deliberate context and code refactoring.
   - **`/to-ctx`** — Compounds verified decisions, domain specs, and lessons back into their single canonical owner (`contexts/` or root contracts), turning `A` into a stronger `A′`.
2. **Layer 2 · Execution & Delivery (`Episodes B, C` — Runs on top of `A`)**:
   Research, grill plans, dispatch parallel work, and run multi-hour verified goals on top of the Layer 1 foundation.
   - **`/ctx-research`** — Deep research grounded in the repo's existing contracts and `contexts/`.
   - **`/ctx-grill`** — Context-aware plan interrogation that cites what the repo already settled and stops at diminishing returns.
   - **`/fan-out`** — Coupling-aware multi-agent dispatch (`research`, `implement`, `review` playbooks) honoring `WORKFLOW.md`, `REVIEW.md`, and single verification budgets.
   - **`/long-horizon`** *(experimental / under rework)* — Spec-gated autonomous execution prototype; current design is too simple for reliable real-world runs and is being redesigned.
   - **`/handoff`** — Minimal-sufficient task transfer across sessions, agents, or compactions by reference rather than duplication.

**Human attention protocols apply across Layer 2.**

- **`/handback`** — Shared agent-to-human layer (select what needs human attention, write one-read prose, and optionally layer `/handback low` cockpit mode without moving the authorization boundary); works referenced by other skills or pasted into `AGENTS.md`.
- **`/just-ask`** — One-shot read-only answer turn; investigates thoroughly and touches nothing.

## 2. What belongs in the scaffold

Start with a real change. Ask what another contributor would need to deliver it correctly in a fresh session.

- **Prevent mistakes in the design.** If two paths implement the same rule inconsistently, give the rule one owner in code. Remove redundant guidance once the interface enforces it.
- **Make results observable.** Give reproducible failures a regression test. Document what the check proves and which decisions still require review. The [review rubric](./skill-contracts.md#4-lightweight-pr-review-rubric) illustrates the boundary for bilingual skills.
- **Keep local decisions discoverable.** Link to the existing owner of project constraints, compatibility commitments, and authorization rules. Prefer plain, versioned artifacts and read-only diagnosis before proposing changes. Avoid hidden prompts, catch-all wrapper skills, and dependencies on a specific agent runtime.
- **Revisit process as models improve.** Replay comparable tasks under the same permissions and acceptance criteria. Remove one aid at a time, such as fixed task decomposition. Compare missed requirements, rework, and elapsed time. Retire the step when it adds cost without improving results. A single task may need no lasting change.

## 3. Five responsibilities of a repository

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

- **Live today**: Repo Setup diagnosis, proportional scaffolding, lossless contract convergence (`/adlc-doctor`), codebase structure auditing (`/arch-doctor`), bug-to-design refactoring (`/to-adlc`), recurring automation alignment (`/automation`), Execution on top of that setup (`/ctx-grill`, `/fan-out`, `/handoff`, `/ctx-research`), human-attention handback (`/handback`, `/just-ask`), and experimental `/long-horizon` (under rework).
- **Planned next (not yet shipped)**: a redesigned `/long-horizon` loop and an offline trajectory-consolidation skill that reads archived runs between episodes and proposes evidence-backed, human-reviewed upgrades back into Layer 1 (`AGENTS.md`, `contexts/`, `verify/`, `REVIEW.md`). Keep future items clearly labeled as TODO rather than claiming live RSI.
