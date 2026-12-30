# Rondo ADLC Architecture

Durable architectural thesis for `keli-wen/rondo`.

## 1. How interaction, execution, and repo foundation work together

Rondo uses **Agentic Development Lifecycle (ADLC)** for how people and agents deliver software together. People set intent, authority, and acceptance criteria. Agents investigate, prototype, implement, and present honest evidence. Real outcomes compound back into the repository so the next task starts from a cleaner, sharper base.

In a musical rondo, the main theme returns after each episode (`A -> B -> A' -> C -> A''`). Rondo groups skills by the job they do. The number of skills can change as those jobs evolve.

The optional [`/rondo` entry point](../skills/rondo/SKILL.md) sits above these groups. It handles straightforward requests directly and loads a specialist only when the task calls for one. It respects the user's limits and each skill's stopping conditions. Its scope ends with the task. All specialist skills remain independently usable.

1. **Human Interaction & Thinking (`H` — 5 skills)**:
   Protect human attention, eliminate ambiguity between "just check" and "teach me", and step back before stacking patches.
   - **`/just-ask`** — One-shot read-only brake: investigate and answer directly, challenge wrong premises, touch nothing.
   - **`/teach`** — Read-only walkthrough and history archaeology: explain mechanisms progressively along real data/user flows and answer "why" strictly from git/PR/context records.
   - **`/zoom-out`** — Step back from the current implementation to question the goal, shared hidden assumptions, and standard industry framing without defaulting to a rewrite.
   - **`/grill-me`** — Low-friction alignment before building: resolve facts and reversible defaults autonomously, route visual/behavioral forks to `/prototype`, and surface only direction-changing human decisions (zero questions is valid).
   - **`/handback`** — Restates unclear replies in plain language and highlights decisions. The shared output principle gives every other skill the same basic communication guidance.

2. **Design & Execution (`B` — 3 skills)**:
   Run on top of the repository's contracts with clean isolation between divergence and implementation.
   - **`/prototype`** — Isolated throwaway artifact to answer one unresolved UX, layout, state, or behavioral question through direct observation before locking production code.
   - **`/fan-out`** — Mode-aware multi-agent dispatch strictly separating **Explore** (prior-free independent divergence), **Execute** (shared-contract parallel implementation), and **Review** (isolated scrutiny), with fresh-vs-resume subagent discipline.
   - **`/handoff`** — Minimal-sufficient task transfer across sessions, agents, or compactions by reference, stamped for freshness and scrubbed of secrets.

3. **Repo Foundation & Automation (`A` — 3 skills)**:
   Maintain the code, instructions, and recurring checks that carry over between tasks.
   - **`/automation`** — A core skill for designing recurring tasks and tuning them from real output. It defines when to stay quiet, what a person needs to decide, and what each run may do. The host handles scheduling. A single design session can improve many future runs.
   - **`/adlc-doctor`** — Instruction and contract doctor (`lite` / `init` / `deep`) that also owns **instruction deletion & model-upgrade unhobbling** (retiring no-op and code-enforced prose).
   - **`/arch-doctor`** — Scale-adaptive heuristic codebase doctor (`lite` / `guard` / `align`) scoped by `git log` hotspots that owns **codebase deletion** (dead code, single-caller pass-through wrappers, and parallel clones).

4. **Compound Back (`A'` — 1 skill)**:
   Turn real sessions, trajectories, reviews, and failures into durable upgrades.
   - **`/distill`** — Single compound-back engine: strip process noise, prevent recurring failures in code/types/tests (deleting superseded prose immediately), persist durable decisions and project axioms into `contexts/` (overwriting stale conclusions), or refine skills — with zero default refactoring bias and zero minimum output.

## 2. Explicit ownership of deletion (anti-sediment)

Adding rules or code feels safe; deleting feels risky. Without explicit deletion owners, every agentic repository accumulates prose sediment and dead code. Rondo binds deletion directly to every write and audit boundary:

- **Dead code, single-caller wrappers, parallel clones** → `/arch-doctor` (repo-wide `subtract before you add` & Deletion Test) + repo `SIMPLIFY.md` (per-PR).
- **Superseded conclusions & redundant prose once code/checks enforce a rule** → `/distill` ("write new = delete old").
- **No-op instructions & obsolete workarounds after frontier model upgrades** → `/adlc-doctor` (unhobbling pass, tracking net always-on byte reduction).
- **Temporary exploration artifacts & noisy prose** → `/prototype` (isolated throwaway scope) + `/handback` / Shared Output Principle.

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
