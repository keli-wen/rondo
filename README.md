<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header.svg" width="100%" alt="Rondo: in a rondo, the theme returns after every episode, never quite the same">
</picture>

[中文版 README](./README.zh-CN.md)

**Rondo is an 11-skill ADLC pack for people and agents building software together.** Use this repository as a reference or [install the skills](#install) to tighten human-agent interaction, run mode-aware execution, and keep your repository self-improving and lean.

## What ADLC means here

The **Agentic Development Lifecycle (ADLC)** is how people and agents deliver software together. People set intent, authority, and acceptance criteria. Agents investigate, prototype, implement, and present honest evidence. Real outcomes compound back into the repository — and outdated rules or dead code get pruned — so the next task starts from a stronger base.

### How the four parts work together (`5 + 3 + 2 + 1 = 11`)

In a musical rondo the theme returns after each episode (`A -> B -> A'`). Rondo caps its core pack at **11 orthogonal skills**, each owning one clear intent — and every write or audit boundary explicitly owns **deletion** so rules and code do not silently bloat:

- **Human Interaction (`H` · 5 skills)** — control agent behavior without memorizing a manual: `/just-ask` (one-turn read-only brake), `/teach` (progressive walkthrough + record-based history archaeology), `/zoom-out` (step back to question goals, hidden assumptions, and standard framing — zero rewrite bias), `/grill-me` (low-friction alignment surfacing only direction-changing human trade-offs), and `/handback` (plain-language reset, decision calibration, and `/handback low`). A compact Shared Output Principle is also synced into every other skill so baseline readability works everywhere.
- **Design & Execution (`B` · 3 skills)** — move from ambiguity to verified code cleanly: `/prototype` (isolated throwaway artifact to settle UX/state questions by direct observation), `/fan-out` (strictly separates **Explore** prior-free divergence, **Execute** shared-contract implementation, and **Review** isolated scrutiny), and `/handoff` (freshness-stamped, secret-redacted transfer by reference).
- **Repo Foundation & Pruning (`A` · 2 skills)** — diagnose, guard, and actively prune: `/adlc-doctor` (instructions, contracts, and model-upgrade unhobbling / no-op deletion) and `/arch-doctor` (hotspot-scoped codebase structure, boundary guards, and dead-code / single-caller wrapper deletion).
- **Compound Back (`A'` · 1 skill)** — close the loop: `/distill` turns completed sessions, trajectories, PR reviews, feedback waves, or recurring bugs into durable upgrades (code/checks, `contexts/` decisions & axioms, or skill refinements) while deleting superseded prose — and treats zero output as a valid outcome.

```mermaid
flowchart LR
  H["Interaction (H)<br/>/just-ask · /teach · /zoom-out · /grill-me · /handback"]
  B["Design & Execution (B)<br/>/prototype · /fan-out · /handoff"]
  A["Repo Foundation (A)<br/>/adlc-doctor · /arch-doctor"]
  AP["Compound Back (A′)<br/>/distill"]

  A --> B
  B --> AP
  AP --> A
  H -.-> A
  H -.-> B
  H -.-> AP
```

## Install

Installation adds the 11 canonical English skills (`v0.3.0`). Your project keeps its own rules and checks. Run `/adlc-doctor` for a read-only diagnosis, or start using the interaction skills right away.

```bash
npx skills@latest add keli-wen/rondo
```

That installs ordinary, unnamespaced skills (`/just-ask`, `/teach`, `/zoom-out`, `/grill-me`, `/handback`, `/prototype`, `/fan-out`, `/handoff`, `/adlc-doctor`, `/arch-doctor`, `/distill`). The same pack is available as a plugin under the `rondo` namespace:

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

Antigravity (generates `rondo-*` prefixed bundle cleanly into `~/.gemini/config/plugins/rondo`):

```bash
python3 scripts/build-agy-plugin.py
```

See [the installation guide](./INSTALL.md) for global/project installs, namespace details, and migrating from `devai@dev-skills`.

## Skills (11 core)

### Human interaction & thinking (`H` · 5)

| When you think… | Use |
|---|---|
| "I'm just asking — check and answer directly, don't touch anything" | `/just-ask` |
| "Walk me through how this works and why it was built this way (from git/PR history, not guesses)" | `/teach` |
| "Wait — are we solving the wrong problem or carrying a broken assumption? What's the standard term for this?" | `/zoom-out` |
| "What genuine direction-changing trade-offs still need my call before we build?" | `/grill-me` |
| "Say that again in plain language" / "Too tired, switch to `/handback low`" | `/handback` |

### Design & execution (`B` · 3)

| When you… | Use |
|---|---|
| want an isolated throwaway preview or runnable experiment to settle a UX, layout, or state question directly | `/prototype` |
| want parallel subagents with explicit **Explore** (prior-free), **Execute** (shared-contract), or **Review** (isolated) modes | `/fan-out` |
| want to transfer ownership or restart in a fresh session by reference, stamped for freshness and scrubbed of secrets | `/handoff` |

### Repo foundation & pruning (`A` · 2)

| When you… | Use |
|---|---|
| want read-only ADLC contract diagnosis (`lite`), proportional scaffolding (`init`), or lossless refactor & model-upgrade unhobbling (`deep`) | `/adlc-doctor` |
| want hotspot-scoped codebase structure diagnosis (`lite`), fast self-explaining boundary guards (`guard`), or subtract-first modular alignment (`align`) | `/arch-doctor` |

### Compound back (`A'` · 1)

| When you… | Use |
|---|---|
| finish a session, PR review, feedback wave, or recurring bug investigation and want durable lessons distilled into code/checks, `contexts/`, or skills (while deleting superseded prose) | `/distill` |

## Explicit ownership of deletion

Adding rules or helpers feels safe; deleting feels risky. Rondo ties pruning to every write and audit boundary:

- **Codebase dead weight & single-caller wrappers** → `/arch-doctor` (`subtract before you add` & Deletion Test) + repo `SIMPLIFY.md`.
- **Superseded conclusions & prose rules newly enforced by code/checks** → `/distill` ("write new = delete old").
- **Bloated `AGENTS.md` & no-op rules after model upgrades** → `/adlc-doctor` (unhobbling pass tracking net byte reduction).
- **Throwaway exploration artifacts & noisy prose** → `/prototype` (isolated scratch) + `/handback` / Shared Output Principle.

## Choosing the scaffold

When a frontier model upgrades, replay representative tasks and remove one aid at a time under constant permissions and acceptance criteria. Retire steps that no longer improve outcomes.

The [repository contract guide](./skills/adlc-doctor/references/contracts.md) separates five responsibilities rather than five mandatory filenames:

| Question | Typical home |
|---|---|
| What behavior and constraints must survive a change? | `AGENTS.md` routes to `contexts/` or existing domain docs |
| When do checks run, how deep do they go, and when do they stop? | Existing CI, workflow scripts, and `WORKFLOW.md` if needed |
| How can someone reproduce the evidence? What can the checks miss? | Tests, `verify/`, and `verify/README.md` |
| Which findings block a merge given the diff and the evidence? | Review rubric or `REVIEW.md`, optionally `SIMPLIFY.md` |
| What style applies to the user interface? | Design system or `DESIGN.md` for projects with a UI |

### Bilingual packs & shared output sync

- `skills/` is the canonical English pack shipped by all install channels (`skills/handback/areas/chinese.md` loads automatically when replying in Chinese). `skills-zh/` is its 1:1 Chinese reading mirror.
- Every non-`handback` skill embeds the canonical block from [`contexts/shared-output-principle.md`](./contexts/shared-output-principle.md) via `python3 scripts/sync-shared-output.py` (enforced by CI), so standalone single-skill installs still deliver clear, honest human-facing replies.

## Contributing

Start with these files when contributing to Rondo:

- Always-on entry and invariants: [`AGENTS.md`](./AGENTS.md) (`CLAUDE.md` symlinks to it)
- Durable architecture & skill contracts: [`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- Deterministic verification suite: [`verify/README.md`](./verify/README.md) (`python3 verify/check.py`)

## References & License

- [mattpocock/skills](https://github.com/mattpocock/skills): inspiration for `grilling` interview mechanics in `/grill-me`, `standards` and `spec-alignment` axes in `/fan-out` review, and lean skill authoring (MIT).
- [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack): inspiration for record-based history archaeology, progressive walkthroughs, throwaway prototyping, premise questioning, and subtraction discipline.
- Licensed under the [MIT License](./LICENSE).
