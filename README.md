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

In a musical rondo the theme returns after each episode. In Rondo, `A → B → A′` describes how a task (`B`) can improve the repository it started from (`A`), while keeping human attention protected at every handback.

- **Repo setup (`A`)** holds the project's constraints, module boundaries, verification methods, and recurring checks. Use `/adlc-doctor` for repository contracts, `/arch-doctor` for code structure, and `/automation` to design or refine recurring automations that earn their interruptions.
- **Execution and delivery (`B`)** brings plan grilling, parallel dispatch, and clean session transfers to a specific goal. Choose `/ctx-grill`, `/fan-out`, or `/handoff` as the task warrants.
- **Return to the repo (`A′`)** when evidence calls for a change. Use `/to-adlc` to trace recurring failures back to code design and context gaps (and `/to-ctx` when filing settled decisions directly). Removing an obsolete rule makes the next task easier too.
- **Human handback (across the loop)** uses `/handback` (paired with `/handoff`) so agent outputs collapse routine passing checks and surface only what needs human judgment, plus `/just-ask` for one-turn read-only answers.

```mermaid
flowchart LR
  A["Repo Setup (A)<br/>/adlc-doctor · /arch-doctor · /automation"]
  B["Execution (B)<br/>/ctx-grill · /fan-out · /handoff"]
  AP["Compound Back (A′)<br/>/to-adlc · /to-ctx"]
  H["Human Decisions<br/>/handback · /just-ask"]

  A --> B
  B --> AP
  AP --> A
  A -.-> H
  B -.-> H
  AP -.-> H
```

## Install

Installation adds skills to your agent. Your project keeps its own rules and checks. Run `/adlc-doctor` for a read-only diagnosis. If you need a starting point, `/adlc-doctor init` proposes a minimal scaffold based on the project's existing code, docs, and CI.

```bash
npx skills@latest add keli-wen/rondo
```

That installs ordinary, unnamespaced skills (`/adlc-doctor`, `/arch-doctor`, `/to-adlc`, `/handoff`, `/handback`, `/automation`, …). The same pack is available as a plugin under the `rondo` namespace (`/rondo:adlc-doctor`, `/rondo:handback`):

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
| want work split across parallel subagents after checking economics, cutting along context coupling, and inheriting the repo's single verification budget | `/fan-out` |
| are about to commit to a plan and want direction-changing gaps interrogated first, citing what the repo already settled | `/ctx-grill` |
| want to hand the current task to another agent or fresh session by reference, carrying only the unpersisted delta | `/handoff` |
| need deep research starting from the repo's existing contracts and `contexts/`, with claim checks and file-back | `/ctx-research` |

### Human attention & handback

| When you… | Use |
|---|---|
| want agent-to-human output aligned with your attention: collapse routine checks, surface decision inputs, write one-read prose, or layer `/handback low` cockpit mode when tired (core also works pasted into `AGENTS.md`) | `/handback` |
| are only asking a question and want an investigated read-only answer without the agent editing anything (one turn, then back to normal) | `/just-ask` |

### Experimental / In iteration

| Skill | Current status |
|---|---|
| `/long-horizon` | **Under rework (not recommended as a primary workflow yet).** The current version is too simple and does not deliver reliable results in real multi-hour runs; kept in-tree while being redesigned. |

Combine skills with `|` to pass the output of the first skill to the next.

```text
/adlc-doctor                        # Read-only repo contract diagnosis
/arch-doctor                        # Read-only codebase topology & SSOT audit
/to-adlc <audit-or-pr-findings>     # Elevate recurring bugs into design + context refactors
/fan-out <task> | /handback         # Parallel work, integrated into a decision-ready handback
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

### Repo setup, structure, and recurring checks

- **`/adlc-doctor`** defaults to read-only diagnosis (`lite`): it flags truncation risks, broken links, conflicting instructions, and hidden prompt tricks or repo-specific wrapper skills. With your approval, `init` adds a proportional scaffold or `deep` reorganizes existing rules while verifying that active constraints survive.
- **`/arch-doctor`** checks the source tree itself (`lite` read-only scan for folder layout, inverted imports, SSOT duplication, and dead code), adds fast self-explaining boundary guards (`guard`) without moving files during hot branches, or executes staged refactoring waves (`align`).
- **`/to-adlc`** takes raw bug lists, scan reports, or PR review comments, verifies claims against code, filters noise, checks whether surface defects hide recurring hardcoding or context gaps, and proposes high-level refactoring Issues.
- **`/automation`** designs new recurring automations or audits noisy existing ones (`doctor` flow) around explicit silence rules, permission boundaries, untrusted-input isolation, and `/handback` decision output.

### Execution on top of repository contracts

- **`/fan-out`** checks single-context economics before splitting, cuts along context coupling rather than work stage, ships dedicated `research`, `implement`, and `review` playbooks (with independent falsification passes), and **inherits the repo's `WORKFLOW.md` / `REVIEW.md` / `verify/` budget** instead of stacking duplicate verifiers.
- **`/ctx-grill`** (and `/ctx-research`) start from `AGENTS.md` and `contexts/`, so constraints the repo already settled are cited instead of re-asked or re-researched.
- **`/handoff`** transfers task ownership across sessions, agents, or compactions by referencing durable artifacts and carrying only the unpersisted delta, with a mandatory secret-redaction pass.

### Human handback & bilingual packs

- **`/handback`** pairs with `/handoff` (agent-to-agent) as the shared agent-to-human layer: it sorts agent output into collapsed routine checks, one-line mechanical details, and human-only decisions, checks decision readiness (`areas/decisions.md`), enforces one-read prose (`areas/prose.md` + `areas/chinese.md`), and lets you explicitly layer `/handback low` (`areas/lowband.md`) when energy is low. **It changes how work is presented, never what may be concluded or authorized.** Its stateless core can also be pasted directly into `AGENTS.md` / `CLAUDE.md`.
- **`/just-ask`** covers one read-only turn: investigate thoroughly, answer with evidence, touch nothing.
- **Language packs**: `skills/` is the English source of truth shipped by all install commands (`skills/handback/areas/chinese.md` loads automatically when replying in Chinese). `skills-zh/` is a 1:1 Chinese reading mirror kept in exact structural parity.

> [!NOTE]
> **In progress / Roadmap**:
> - **Redesigning `/long-horizon`**: replacing the current overly simple orchestrator with a stronger spec-and-verification loop.
> - **Offline trajectory consolidation**: a human-reviewed pass that reads archived runs between episodes and proposes evidence-backed upgrades back into Repo Setup (`AGENTS.md`, `contexts/`, `verify/`, `REVIEW.md`).

## Contributing

Start with these files when contributing to Rondo.

- Always-on entry and invariants: [`AGENTS.md`](./AGENTS.md) (`CLAUDE.md` symlinks to it)
- Durable architecture & skill contracts: [`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- Deterministic verification suite: [`verify/README.md`](./verify/README.md) (`python3 verify/check.py` / `python3 verify/check.py --smoke`)

## References & License

- [mattpocock/skills](https://github.com/mattpocock/skills): repository organization inspiration; `ctx-grill` adapts its `grilling` interview engine and `fan-out:review` adapts its standards and spec-alignment axes (MIT).
- Licensed under the [MIT License](./LICENSE).
