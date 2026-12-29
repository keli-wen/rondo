# Install Rondo

[中文版](./INSTALL.zh-CN.md)

Everything below installs `skills/`, the English pack (`v0.3.0`, 11 core skills). `skills-zh/` is its 1:1 Chinese reading mirror rather than a separate release; see [Reading the skills in Chinese](#reading-the-skills-in-chinese).

## Install as ordinary skills

This route works across agents supported by the `skills` CLI. Skills are installed without a plugin namespace, so you invoke `/just-ask`, `/teach`, `/zoom-out`, `/grill-me`, `/handback`, `/prototype`, `/fan-out`, `/handoff`, `/adlc-doctor`, `/arch-doctor`, and `/distill` by their own names.

### Project install

Install into the current project:

```bash
npx skills@latest add keli-wen/rondo
```

### Global install

Add `-g` to make the skills available across projects:

```bash
npx skills@latest add keli-wen/rondo -g
```

The installer can target a specific agent with `-a`, for example `-a codex`, `-a claude-code`, or `-a gemini-cli`.

## Install as a plugin

Plugin installation keeps the skills together under the `rondo` namespace. For example, `/adlc-doctor` becomes `/rondo:adlc-doctor` and `/handback` becomes `/rondo:handback`.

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

Antigravity (AGY, generates a `rondo-*` prefixed plugin bundle so skills stay grouped without collisions in AGY's flat skill namespace):

```bash
python3 scripts/build-agy-plugin.py
```

These are terminal commands. You do not need to start an interactive Codex or Claude Code session first.

## First command after install (Step 1 first)

Open any repository and diagnose its ADLC foundation first (read-only, zero edits):

```text
/adlc-doctor
```

If the repository already has `AGENTS.md` or `CLAUDE.md`, Rondo scores truncation risk, routing, no-op prose, hidden wrapper hacks, and cross-contract conflicts — and offers `/adlc-doctor deep` for a lossless refactor and unhobbling pass. If it has no setup yet, Rondo reports readiness gaps and offers `/adlc-doctor init` to propose minimal, proportional scaffolds. Once the repo foundation is in place, the interaction, execution, and distillation skills (`/just-ask`, `/teach`, `/zoom-out`, `/grill-me`, `/prototype`, `/fan-out`, `/handoff`, `/handback`, `/distill`) reinforce the full loop.

## Migrating from devai

Rondo replaces the legacy `devai` plugin namespace and the `dev-skills` marketplace name. Existing installations do not automatically become `rondo@rondo`; replace the old plugin and marketplace with the new ones (for Claude Code project or local installs, pass the matching `--scope project` or `--scope local`):

Codex:

```bash
codex plugin remove devai@dev-skills
codex plugin marketplace remove dev-skills
codex plugin marketplace add keli-wen/rondo
codex plugin add rondo@rondo
```

Claude Code:

```bash
claude plugin uninstall devai@dev-skills
claude plugin marketplace remove dev-skills
claude plugin marketplace add keli-wen/rondo
claude plugin install rondo@rondo
```

If you installed ordinary skills with `npx skills`, keep using `/adlc-doctor`, `/handoff`, `/handback`, and the other unnamespaced names, and re-run `npx skills@latest add keli-wen/rondo` to pick up the latest updates.

For command details, see the [Codex plugin reference](https://learn.chatgpt.com/docs/developer-commands#codex-plugin), [Codex marketplace guide](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli), and [Claude Code plugin reference](https://code.claude.com/docs/en/plugins/cli-reference).

## Reading the skills in Chinese

`skills-zh/` holds a 1:1 Chinese mirror of every skill under the same names. It exists so Chinese-speaking users can read what each rule says; the agent itself does not need it. The English pack already mirrors the user's language when it replies, and it carries the Chinese-specific writing rules in `skills/handback/areas/chinese.md`.

The mirror follows `skills/` and has no install path of its own. Nothing stops you from installing it, but the skill names collide with the English pack, so remove one before adding the other.
