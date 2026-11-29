<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header.svg" width="100%" alt="Rondo: in a rondo, the theme returns after every episode, never quite the same">
</picture>

[中文版 README](./README.zh-CN.md)

Two-layer skills for the **Agentic Development Lifecycle (ADLC)**: build a well-organized, agent-native repository first, then run verified execution on top of it.

## Why two layers — and why Setup matters more than Execution

The agent ecosystem already has plenty of execution skills: loops, multi-agent dispatch, plan grilling, coding playbooks. On a messy repository, execution skills burn tokens, re-ask settled questions, and trip over contradictory rules. **Execution only pays off on top of a well-organized, agent-native repository.**

More importantly, **a stronger repository setup is where ADLC and real cross-run self-improvement actually live.** Every contract you clarify, every trap you catch early, and every verified lesson you compound into the repository makes run `N+1` smarter than run `N` — through plain, versioned scaffolds and opt-in diagnostics, never hidden prompt hacks or harness lock-in.

Rondo mirrors the musical rondo form (`A → B → A' → C → A''`) across two explicit layers:

- **Step 1 · Repo Setup & Foundation (`Theme A` — Primary)**: Diagnose, scaffold, and continuously strengthen the repository itself (`/adlc-doctor`, `/to-ctx`). Clean always-on instructions, progressive-disclosure `contexts/`, tiered `WORKFLOW.md`, runnable `verify/`, and calibrated `REVIEW.md`.
- **Step 2 · Execution & Delivery (`Episodes B, C` — Runs on top of `A`)**: Ground research, grill plans, dispatch parallel work, and run multi-hour verified goals on that foundation (`/ctx-research`, `/ctx-grill`, `/fan-out`, `/long-horizon`, `/handoff`), wrapped by human-attention protocols (`/lowband`, `/readout`, `/just-ask`).

![Rondo two-layer ADLC architecture](./assets/overview.svg)

## Install

```bash
npx skills@latest add keli-wen/rondo
```

That installs ordinary, unnamespaced skills (`/adlc-doctor`, `/long-horizon`, `/handoff`, …). The same pack is available as a plugin under the `rondo` namespace (`/rondo:adlc-doctor`, `/rondo:long-horizon`):

Codex:

```bash
codex plugin marketplace add keli-wen/rondo
codex plugin add rondo@rondo
```

Claude Code:

```bash
claude plugin marketplace add keli-wen/rondo
claude plugin install rondo@rondo
```

See [the installation guide](./INSTALL.md) for global and project installs, namespace behavior, and migrating from `devai@dev-skills`.

## Start in two steps

1. **Setup the repo first (zero edits to start)** — Run `/adlc-doctor` in any repository for a read-only diagnosis of truncation risk, hidden wrapper hacks, and cross-contract clashes. If the repo has no setup yet, run `/adlc-doctor init` to propose minimal, proportional scaffolds; if existing instructions are bloated or conflicting, run `/adlc-doctor deep` for a lossless refactor.
2. **Run execution on top of it** — Use `/ctx-grill` and `/ctx-research` grounded in your repo's contracts, dispatch parallel work with `/fan-out`, or drive multi-hour goals with `/long-horizon`. Close every loop with `/to-ctx` so verified lessons strengthen Step 1 for the next run.

## Skills

### Step 1 · Repo Setup & Foundation (Theme `A` — Start Here)

Everything that transforms a repository into an agent-native codebase and compounds lessons across runs.

| When you… | Use |
|---|---|
| want to diagnose an existing repo (`lite`, read-only), proportionally scaffold ADLC in a new repo (`init`), or losslessly align bloated/conflicting contracts (`deep`) | `/adlc-doctor` |
| have verified conclusions in chat that belong in permanent repo memory (`contexts/` for domain specs, or root contracts for global invariants, review pitfalls, and checks) | `/to-ctx` |

### Step 2 · Execution & Delivery (Episodes `B, C` — Runs on a Well-Organized Repo)

Execution primitives designed to leverage the contracts, `contexts/`, and `verify/` foundation built in Step 1.

| When you… | Use |
|---|---|
| have a goal worth hours of autonomous work: align Gate 1 with `WORKFLOW.md` and `verify/README.md`, set a three-layer model policy, let the agent run, and review the live board | `/long-horizon` |
| need deep research starting from the repo's existing contracts and `contexts/`, with adversarial claim checks and file-back | `/ctx-research` |
| are about to commit to a plan and want direction-changing gaps interrogated first, citing what the repo already settled | `/ctx-grill` |
| want work split across parallel subagents — after checking economics, cutting along context coupling, and inheriting the repo's single verification budget | `/fan-out` |
| want to hand the current task to another agent or fresh session by reference, carrying only the unpersisted delta | `/handoff` |

### Human Attention Protocol (Wraps Step 2)

| When you… | Use |
|---|---|
| are mentally drained while work must keep moving: shift information digestion to the agent and receive at most one two-option decision with a recommendation | `/lowband` |
| find agent replies dense and tiring: enforce one claim per sentence, action in the verb, and uncertainty bound to the claim it belongs to (also works pasted into `AGENTS.md`) | `/readout` |
| are only asking a question and want an investigated read-only answer without the agent editing anything — one turn, then back to normal | `/just-ask` |

Compose skills left-to-right with pipes; dependencies stay strictly downward and acyclic:

```text
/adlc-doctor                        # Step 1: read-only repo diagnosis
/adlc-doctor init                   # Step 1: proportional ADLC scaffold
/ctx-research <topic> | /to-ctx     # Step 2 -> Step 1: research, then compound into repo
/fan-out <task> | /to-ctx           # Step 2 -> Step 1: dispatch, then archive conclusions
```

## 🧭 Design philosophy

### Step 1 deep dive: scaffolds and diagnostics, never hidden hacks

Most agent setups degrade into hidden hacks: sprawling prompt dumps truncated by harness caps, private `<repo>-dev` catch-all router skills hiding rules behind four hops of indirection, or bloated checklists that duplicate linters and fight frontier models.

Rondo takes the opposite stance — **explicit, auditable scaffolds and high-signal diagnostics**:

- **Separate five orthogonal functions, not five mandatory filenames** (full spec in [`skills/adlc-doctor/references/contracts.md`](./skills/adlc-doctor/references/contracts.md)):

| Function | Canonical carrier | Owns |
|---|---|---|
| **1. Always-on identity & routing** | `AGENTS.md` / `CLAUDE.md` | Repo identity, 5–7 high-consequence global invariants, grouped one-hop scenario routes, essential commands & gotchas (`< 120 lines`, `< 8 KB`) |
| **2. Constructive domain memory** | `contexts/` + `CONTEXT_MAP.md` | Module specs, architectural boundaries, compatibility contracts, decision rationale |
| **3. Tiered dispatch & convergence** | `WORKFLOW.md` + executable flows | Verification & review routing by `(blast radius × stage / DAG role)`, decoupling fast preview loops and pure ops fixes from merge gates, Critic/Judge separation, `1 + 1` Scope-Frozen convergence |
| **4. Reproducible evidence** | `verify/` + `verify/README.md` | Runnable checks (`unit`, `mock`, `integration`, `gate`) and isolated `smoke` harnesses with cost and explicit blind spots |
| **5. Diff adjudication & style** | `REVIEW.md` *(+ optional `SIMPLIFY.md`, `DESIGN.md`)* | Repo-specific failure priors, real-incident `BLOCKER` floor, non-`BLOCKER` mute list, test adequacy & tier fit, and delete-over-patch subtraction |

- **Split only when distinct readers or triggers exist**: never grade repository maturity by counting root markdown files. A small library or skill pack needs `AGENTS.md`, `contexts/CONTEXT_MAP.md`, and `verify/README.md` — not empty ceremonial stubs.
- **Explicit precedence hierarchy**: `AGENTS.md > verify/ > REVIEW.md > DESIGN.md > SIMPLIFY.md`. Every subtraction or mute rule declares its applicability boundary so agents never ping-pong across rounds.
- **How `/adlc-doctor` operates in two steps**:
  1. **`lite` (default, read-only)**: scores entry size and truncation risk, flags `<repo>-dev` wrapper hacks, broken links, flat routing tables, and cross-contract conflicts — or reports ADLC readiness gaps when unconfigured.
  2. **`init` or `deep` (after confirmation)**: `init` surveys an unconfigured repo's real stack, CI, and risk surfaces to scaffold only what the repo earns; `deep` fans out parallel read-only auditors, runs a 4-probe conflict walkthrough, migrates detail losslessly into canonical homes, and verifies zero dropped rules in a fresh context.

### Step 2 deep dive: execution that builds on Step 1

Every execution skill in Rondo becomes sharper when Step 1 is in place:

- **`/ctx-grill` & `/ctx-research`** start from `AGENTS.md` and `contexts/`, so constraints the repo already settled are cited instead of re-asked or re-researched, and resolved conclusions flow back into Step 1 via `/to-ctx`.
- **`/fan-out`** checks single-context economics before splitting, cuts along context coupling rather than work stage, ships dedicated `research`, `implement`, and `review` playbooks, and **inherits the repo's `WORKFLOW.md` / `REVIEW.md` / `verify/` budget** instead of stacking duplicate verifiers or 1-agent-per-nit reviews.
- **`/long-horizon`** places humans at exactly two gates — **Spec** before and **Review** after — while deferring to the repo's `WORKFLOW.md` and `verify/README.md`:
  - **Gate 1 (Spec)**: runs the goal through `/ctx-grill` until every Done-when names a runnable check, sets an explicit **authorization envelope**, and records both DAG-tiered verification and a **three-layer model policy** (orchestrator / execution worker / verifier tiers) in `goal.md`.
  - **Autonomous run**: orchestrates through `/fan-out` under a single verification budget. Worker claims are never evidence; a failure buys one contract rewrite around failure evidence, never a verbatim repeat.
  - **Live board (`report.html`)**: copied from `assets/report-template.html`, layout-checked at `375px` and `1440px` by `scripts/check-report.py`, and refreshed by rewriting only `lh-data`. Everything shown comes strictly from workspace state files (`goal.md`, `ledger.json`, `log.md`, `next.md`, `events.jsonl`).
  - **Graduation back to Step 1**: distills durable findings through `/to-ctx`, runs an optional `/adlc-doctor` lite check if contracts changed, and archives `.long-horizon/<goal-slug>/` instead of deleting it.

![Long Horizon live run board](./assets/long-horizon-board.png)

- **`/handoff`** transfers task ownership across sessions, agents, or compactions by referencing durable artifacts and carrying only the unpersisted delta, with a mandatory secret-redaction pass.

### Human attention protocols & bilingual packs

- **`/lowband`** stays active across turns when your energy is low: the agent absorbs exploration noise, decides safe reversible details, and brings back at most one direction-changing decision as a two-option choice with a recommendation. **Information-processing load moves toward the agent; authorization never moves.**
- **`/readout`** attacks sentence density rather than length: one claim per sentence, action in the verb, known before new, and uncertainty bound to its specific claim. Every rule explains the reader cost it saves instead of listing banned words, so it works both invoked as `/readout` and pasted directly into `AGENTS.md` / `CLAUDE.md`. **It governs how things are said, never what may be concluded.**
- **`/just-ask`** covers one read-only turn: investigate thoroughly, answer with evidence, touch nothing.
- **Language packs**: `skills/` is the English source of truth shipped by all install commands (`skills/readout/references/chinese.md` loads automatically when replying in Chinese). `skills-zh/` is a 1:1 Chinese reading mirror kept in exact structural parity.

> [!NOTE]
> **Roadmap (TODO)**:
> - **Offline trajectory consolidation ("dreaming")**: a human-reviewed consolidation skill that reads archived `.long-horizon/` runs (`events.jsonl`, `log.md`, `ledger.json`) between episodes to propose evidence-backed upgrades back into Step 1 (`AGENTS.md`, `contexts/`, `verify/`, `REVIEW.md`).
> - **Composition cookbook**: concrete two-layer ADLC workflow examples across repo sizes.

## Dogfooding & contributing

`keli-wen/rondo` practices its own proportional Step 1 setup:

- Always-on entry and invariants: [`AGENTS.md`](./AGENTS.md) (`CLAUDE.md` symlinks to it)
- Durable architecture & skill contracts: [`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- Deterministic verification suite: [`verify/README.md`](./verify/README.md) (`python3 verify/check.py` / `python3 verify/check.py --smoke`)

## References & License

- [mattpocock/skills](https://github.com/mattpocock/skills): repository organization inspiration; `ctx-grill` adapts its `grilling` interview engine and `fan-out:review` adapts its standards and spec-alignment axes (MIT).
- Licensed under the [MIT License](./LICENSE).
