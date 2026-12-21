<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header.svg" width="100%" alt="Rondo: in a rondo, the theme returns after every episode, never quite the same">
</picture>

[中文版 README](./README.zh-CN.md)

**Rondo is an ADLC scaffold for people and agents building software together.** Use this repository as a reference or [install the skills](#install) to diagnose and improve your own project.

## What ADLC means here

The **Agentic Development Lifecycle (ADLC)** is how people and agents deliver software together. People set the goal, define what the agent may do, and agree on acceptance criteria. The agent works within those limits and presents evidence. Review findings and production feedback inform the next change.

The scaffold consists of code interfaces, project constraints, verification tools, and review criteria. Imagine a new agent arriving without the previous conversation. Can it find the behavior it must preserve, verify its change, and tell which questions still need judgment after the checks pass?

### Use this repository as a reference

No installation is required. Consider `/handoff`. A request to hand off work grants no permission to push code. Two independent edits in a temporary copy show where automation stops.

| Change to the Chinese mirror | Result of `python3 verify/check.py` | Review decision |
|---|---|---|
| Remove the [Chinese file](./skills-zh/handoff/SKILL.md) | Fails on the missing file | Restore the mirror |
| Keep the file but translate a handoff request as permission to push | Passes | Compare with the [English source](./skills/handoff/SKILL.md) and correct the permission change |

The [entry point](./AGENTS.md) identifies the authoritative version. The [verification guide](./verify/README.md) says what the checks prove. The [review rubric](./contexts/skill-contracts.md#4-lightweight-pr-review-rubric) asks whether both versions permit the same actions for the same request.

Try it in your project. Pick a recurring problem and give your agent a real failure report with this prompt.

> Investigate this failure and related code without making changes. Identify the behavior to preserve, whether existing checks would catch a recurrence, and what still needs review. Consider an interface change or regression test first. Explain how to reuse existing docs or CI where they already address the problem. Suggest a follow-up task that would show whether the fix worked.

### How the two layers work together

In a musical rondo the theme returns after each episode. In Rondo, `A → B → A′` describes how a task (B) can improve the repository it started from (A).

- **Repo setup (A)** holds the project's constraints, module boundaries, verification methods, and recurring checks. Use `/adlc-doctor` for repository contracts, `/arch-doctor` for code structure, and `/automation` to design or refine recurring automations that earn their interruptions.
- **Execution and delivery (B)** brings research, implementation, verification, and review to a specific goal. Choose `/ctx-grill`, `/fan-out`, or `/long-horizon` as the task warrants.
- **Return to the repo (A′)** when evidence calls for a change. Use `/to-adlc` to investigate recurring failures and `/to-ctx` to file settled decisions where they belong. Removing an obsolete rule can make the next task easier too.

![Rondo two-layer ADLC architecture](./assets/overview.svg)

## Install

Installation adds skills to your agent. Your project keeps its own rules and checks. Run `/adlc-doctor` for a read-only diagnosis. If you need a starting point, `/adlc-doctor init` proposes a minimal scaffold based on the project’s existing code, docs, and CI.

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

## Skills

These tables describe the skills in this source tree. Installed versions may differ.

### Repo setup and ongoing improvement

| When you… | Use |
|---|---|
| want to diagnose an existing repo (`lite`, read-only), proportionally scaffold ADLC in a new repo (`init`), or losslessly align bloated/conflicting contracts (`deep`) | `/adlc-doctor` |
| want a heuristic, scale-adaptive audit of source-tree layout, reverse imports, SSOT duplication, and dead code (`lite`), a 5-minute self-explaining boundary guard (`guard`), or conflict-safe modular refactoring (`align`) | `/arch-doctor` |
| want to design a recurring automation from an intention or refine a noisy, unhelpful existing one so every run earns its interruption | `/automation` |
| need to trace recurring bugs or review findings to code design and context gaps and propose refactors | `/to-adlc` |
| have verified conclusions in chat that belong in permanent repo memory (`contexts/` for domain specs, or root contracts for global invariants, review pitfalls, and checks) | `/to-ctx` |

### Execution and delivery

| When you… | Use |
|---|---|
| have a goal worth hours of autonomous work: align Gate 1 with `WORKFLOW.md` and `verify/README.md`, set a three-layer model policy, let the agent run, and review the live board | `/long-horizon` |
| need deep research starting from the repo's existing contracts and `contexts/`, with adversarial claim checks and file-back | `/ctx-research` |
| are about to commit to a plan and want direction-changing gaps interrogated first, citing what the repo already settled | `/ctx-grill` |
| want work split across parallel subagents — after checking economics, cutting along context coupling, and inheriting the repo's single verification budget | `/fan-out` |
| want to hand the current task to another agent or fresh session by reference, carrying only the unpersisted delta | `/handoff` |

### Human attention protocols

| When you… | Use |
|---|---|
| want agent-to-human output aligned with your attention — collapse routine checks, surface decision inputs, write one-read prose, or layer `/handback low` cockpit mode when tired (core also works pasted into `AGENTS.md`) | `/handback` |
| are only asking a question and want an investigated read-only answer without the agent editing anything — one turn, then back to normal | `/just-ask` |

Combine skills with `|` to pass the output of the first skill to the next.

```text
/adlc-doctor                        # Step 1: read-only repo diagnosis
/adlc-doctor init                   # Step 1: proportional ADLC scaffold
/ctx-research <topic> | /to-ctx     # Step 2 -> Step 1: research, then compound into repo
/fan-out <task> | /to-ctx           # Step 2 -> Step 1: dispatch, then archive conclusions
```

## Choosing the scaffold

When a model changes, replay a few representative tasks. Remove one process step at a time and compare acceptance results, rework, and elapsed time. For example, let the agent decide how to split the work. If the results hold up, retire the fixed decomposition step. Keep the project's permissions and acceptance criteria constant throughout the comparison.

The [repository contract guide](./skills/adlc-doctor/references/contracts.md) separates five responsibilities. Use the questions to find where your project already answers them.

| Question | Typical home |
|---|---|
| What behavior and constraints must survive a change? | `AGENTS.md` points to details in `contexts/` or existing domain docs |
| When do checks run, how deep do they go, and when do they stop? | Existing CI, workflow scripts, and `WORKFLOW.md` if needed |
| How can someone reproduce the evidence? What can the checks miss? | Tests, `verify/`, and a verification guide |
| Which findings block a merge given the diff and the evidence? | Review rubric or `REVIEW.md`, optionally `SIMPLIFY.md` |
| What style applies to the user interface? | Design system or `DESIGN.md` for projects with a UI |

Split out a file when readers, triggers, or update schedules differ. Rondo keeps its review rubric in the skill contracts and runs its checks directly in [CI](./.github/workflows/verify.yml).

### Repository diagnosis

By default, `/adlc-doctor` reports missing or conflicting guidance, broken links, and instructions at risk of truncation. It also flags hidden prompt tricks and project-specific wrapper skills that bury important rules. With your approval, `init` adds the agreed scaffold or `deep` reorganizes existing rules and checks that the original constraints survive.

### How execution uses repository contracts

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

- **`/handback`** pairs with `/handoff` (agent-to-agent) as the shared agent-to-human layer: it sorts agent output into collapsed routine checks, one-line mechanical details, and human-only decisions, enforces one-read prose (`areas/prose.md` + `areas/chinese.md`), checks decision readiness (`areas/decisions.md`), and lets you explicitly layer `/handback low` (`areas/lowband.md`) when energy is low. **It changes how work is presented, never what may be concluded or authorized.** Its stateless core can also be pasted directly into `AGENTS.md` / `CLAUDE.md`.
- **`/just-ask`** covers one read-only turn: investigate thoroughly, answer with evidence, touch nothing.
- **Language packs**: `skills/` is the English source of truth shipped by all install commands (`skills/handback/areas/chinese.md` loads automatically when replying in Chinese). `skills-zh/` is a 1:1 Chinese reading mirror kept in exact structural parity.

> [!NOTE]
> **Roadmap (TODO)**:
> - **Offline trajectory consolidation ("dreaming")**: a human-reviewed consolidation skill that reads archived `.long-horizon/` runs (`events.jsonl`, `log.md`, `ledger.json`) between episodes to propose evidence-backed upgrades back into Step 1 (`AGENTS.md`, `contexts/`, `verify/`, `REVIEW.md`).
> - **Composition cookbook**: concrete two-layer ADLC workflow examples across repo sizes.

## Contributing

Start with these files when contributing to Rondo.

- Always-on entry and invariants: [`AGENTS.md`](./AGENTS.md) (`CLAUDE.md` symlinks to it)
- Durable architecture & skill contracts: [`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- Deterministic verification suite: [`verify/README.md`](./verify/README.md) (`python3 verify/check.py` / `python3 verify/check.py --smoke`)

## References & License

- [mattpocock/skills](https://github.com/mattpocock/skills): repository organization inspiration; `ctx-grill` adapts its `grilling` interview engine and `fan-out:review` adapts its standards and spec-alignment axes (MIT).
- Licensed under the [MIT License](./LICENSE).
