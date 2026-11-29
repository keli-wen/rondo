# Rondo

Rondo is a bilingual **Agentic Development Lifecycle (ADLC)** skill pack structured in two layers: **Repo Setup** first (scaffolds, diagnostics, and durable memory — where agent-native engineering and self-improvement actually live), and **Execution** second (research, grilling, fan-out, and long-horizon delivery running on top of a well-organized repo).
`skills/` (English) is the canonical source of truth; `skills-zh/` is its 1:1 Chinese reading mirror. Load deeper specs on demand via the scenario routes below rather than duplicating rules here.

## Scenario routing

### Architecture & ADLC vision
- Two-layer ADLC thesis (Setup first, Execution second), anti-hack boundary, and 5-function contract model: [`contexts/adlc-architecture.md`](./contexts/adlc-architecture.md)
- Durable context registry and `/to-ctx` placement rules: [`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)

### Authoring & reviewing skills
- Skill contracts, frontmatter schema, EN↔ZH parity, DAG rules, and review rubric: [`contexts/skill-contracts.md`](./contexts/skill-contracts.md)
- Five-function ADLC contract spec and 4-probe conflict audit: [`skills/adlc-doctor/references/contracts.md`](./skills/adlc-doctor/references/contracts.md)
- Long-horizon board template and event schema: [`skills/long-horizon/references/report.md`](./skills/long-horizon/references/report.md) and [`skills/long-horizon/references/events.md`](./skills/long-horizon/references/events.md)

### Verification, packaging & docs
- Runnable checks, smoke tests, and explicit blind spots: [`verify/README.md`](./verify/README.md)
- Install channels (`npx skills`, Codex, Claude Code) and plugin manifests: [`INSTALL.md`](./INSTALL.md), [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json), [`.codex-plugin/plugin.json`](./.codex-plugin/plugin.json)
- GitHub label taxonomy: [`.github/labels.yml`](./.github/labels.yml)

## Global invariants

1. **English source of truth, 1:1 Chinese mirror**: every edit to `skills/` must land in `skills-zh/` in the same PR with matching directory and file structure.
2. **Monolingual packs**: keep `skills/` pure English and `skills-zh/` pure Chinese (Chinese-only writing rules live in `skills/readout/references/chinese.md`).
3. **Downward-only skill DAG**: skill dependencies must remain acyclic; reference sibling skills with `/name` slash notation; never add hard dependencies on external repos.
4. **Explicit scaffolds, zero hidden hacks or private leaks**: never introduce hidden prompt tricks, repo-specific catch-all wrappers, private paths (`/Users/...`), or internal project names into public skills.
5. **Synchronized manifests**: keep `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, and `.agents/plugins/marketplace.json` aligned on version, description, and keywords.
6. **Verify before claiming done**: run `python3 verify/check.py` (and `--smoke` when touching `report-template.html` or `check-report.py`) before finalizing any PR.

## Layout, commands & gotchas

- **Directories**: `skills/` (canonical EN pack), `skills-zh/` (ZH mirror), `contexts/` (durable repo docs), `verify/` (deterministic checks), `assets/` (brand SVGs, overview diagrams, board screenshots), `.github/` (CI, labels, templates).
- **Fast check (< 1s)**: `python3 verify/check.py`
- **Full smoke check** (requires Chrome/Chromium): `python3 verify/check.py --smoke`
- **Git gotcha**: local developer machines may hold untracked personal symlinks inside `skills/` (e.g., from local plugin testing) and git-excluded notes under `.local/`. Stage files explicitly; never run `git add skills/` or `git add -A` blindly.
