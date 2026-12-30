<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header.svg" width="100%" alt="Rondo: in a rondo, the theme returns after every episode, never quite the same">
</picture>

[中文版 README](./README.zh-CN.md)

**Rondo — Agent skills for getting more done with less human attention.**

Give your coding agent a goal and the limits that matter. Rondo investigates, verifies the result, and brings you the decisions that could change the direction of the work.

## Getting Started

[Install Rondo](./INSTALL.md), open a project, and choose [`/rondo:rondo`](./skills/rondo/SKILL.md). Add your request in plain language. This example uses the Claude Code plugin. [Other hosts](./INSTALL.md#invocation) spell the same entry point differently.

```text
/rondo:rondo Every retry sends two notifications. Find out why. Leave the code alone for now.
```

Rondo traces the retry, explains what it found and what remains uncertain, then stops. When you're ready, follow up with “Fix it and add a regression test.” You can leave off the command for the rest of that task.

## When to use it

| Your request | What Rondo does |
|---|---|
| “Fix the typo on this button.” | Makes the edit and checks the result directly. |
| “Let me try autosave and manual submission on this form.” | Shows both behaviors in an isolated prototype and waits for your choice before changing production code. |
| “My daily CI report is too noisy. Stay quiet when everything passes.” | Uses the current instructions and a sample report to tune alerts, including what happens if the check itself breaks. |

## Individual skills

Rondo loads these skills as needed. You can also use them directly. The table shows their names without a plugin prefix.

| I want to… | Skill |
|---|---|
| Get a checked answer without changing anything | [`/just-ask`](./skills/just-ask/SKILL.md) |
| Understand a design through the code and its history | [`/teach`](./skills/teach/SKILL.md) |
| Check whether we're solving the right problem | [`/zoom-out`](./skills/zoom-out/SKILL.md) |
| Resolve the trade-offs that matter before building | [`/grill-me`](./skills/grill-me/SKILL.md) |
| Hear it again in plain language and see what I need to decide | [`/handback`](./skills/handback/SKILL.md) |
| Try an interaction before committing to it | [`/prototype`](./skills/prototype/SKILL.md) |
| Split independent exploration, implementation, or review across agents | [`/fan-out`](./skills/fan-out/SKILL.md) |
| Transfer work to another session or owner | [`/handoff`](./skills/handoff/SKILL.md) |
| Design a recurring task or tune a noisy automation | [`/automation`](./skills/automation/SKILL.md) |
| Find conflicting repo instructions and gaps in verification | [`/adlc-doctor`](./skills/adlc-doctor/SKILL.md) |
| Investigate module boundaries and redundant code | [`/arch-doctor`](./skills/arch-doctor/SKILL.md) |
| Turn completed work into lasting improvements | [`/distill`](./skills/distill/SKILL.md) |

## Design

The main theme of a rondo returns after each episode. In Rondo, each task can improve the next one. For example, turn a recurring failure into a check and use `/automation` to decide when it should interrupt someone. The [ADLC architecture guide](./contexts/adlc-architecture.md) explains how people and agents share the work.

<details>
<summary>Repository maintenance, checks, and bilingual sync</summary>

### Explicit ownership of deletion

Adding rules or helpers feels safe; deleting feels risky. Rondo ties pruning to every write and audit boundary:

- **Codebase dead weight & single-caller wrappers** → `/arch-doctor` (`subtract before you add` & Deletion Test) + repo `SIMPLIFY.md`.
- **Superseded conclusions & prose rules newly enforced by code/checks** → `/distill` ("write new = delete old").
- **Bloated `AGENTS.md` & no-op rules after model upgrades** → `/adlc-doctor` (unhobbling pass tracking net byte reduction).
- **Throwaway exploration artifacts & noisy prose** → `/prototype` (isolated scratch) + `/handback` / Shared Output Principle.

### Choosing the scaffold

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

</details>

## Contributing

Start with these files when contributing to Rondo:

- Always-on entry and invariants: [`AGENTS.md`](./AGENTS.md) (`CLAUDE.md` symlinks to it)
- Durable architecture & skill contracts: [`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- Deterministic verification suite: [`verify/README.md`](./verify/README.md) (`python3 verify/check.py`)

## References & License

- [mattpocock/skills](https://github.com/mattpocock/skills): inspiration for `grilling` interview mechanics in `/grill-me`, `standards` and `spec-alignment` axes in `/fan-out` review, and lean skill authoring (MIT).
- [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack): inspiration for the single entry point, on-demand skill selection, record-based history archaeology, progressive walkthroughs, throwaway prototyping, premise questioning, and subtraction discipline.
- Licensed under the [MIT License](./LICENSE).
