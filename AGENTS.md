# Rondo

Rondo is a bilingual **Agentic Development Lifecycle (ADLC)** skill pack uniting human-agent interaction, mode-aware execution, and repository self-improvement (`A -> B -> A'`).
`skills/` (English) is the canonical source of truth; `skills-zh/` is its 1:1 Chinese reading mirror. Load deeper specs on demand via the scenario routes below rather than duplicating rules here.

## Scenario routing

### Architecture & ADLC vision
- Four-part 11-skill architecture (`H` Interaction · `B` Execution · `A` Repo Foundation · `A'` Compound Back) and deletion ownership: [`contexts/adlc-architecture.md`](./contexts/adlc-architecture.md)
- Durable context registry and `/distill` placement rules: [`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- Canonical human-facing output principle synced across skills: [`contexts/shared-output-principle.md`](./contexts/shared-output-principle.md)

### Authoring & reviewing skills
- Skill contracts, frontmatter schema, EN↔ZH parity, DAG rules, and review rubric: [`contexts/skill-contracts.md`](./contexts/skill-contracts.md)
- Five-function ADLC contract spec and 4-probe conflict audit: [`skills/adlc-doctor/references/contracts.md`](./skills/adlc-doctor/references/contracts.md)

### Verification, packaging & docs
- Runnable checks and explicit blind spots: [`verify/README.md`](./verify/README.md)
- Install channels (`npx skills`, Codex, Claude Code, Antigravity) and plugin manifests: [`INSTALL.md`](./INSTALL.md), [`.claude-plugin/plugin.json`](./.claude-plugin/plugin.json), [`.codex-plugin/plugin.json`](./.codex-plugin/plugin.json)
- GitHub label taxonomy: [`.github/labels.yml`](./.github/labels.yml)

## Global invariants

1. **English source of truth, 1:1 Chinese mirror**: every edit to `skills/` must land in `skills-zh/` in the same change with matching directory and file structure.
2. **Monolingual packs**: keep `skills/` pure English and `skills-zh/` pure Chinese (Chinese-only writing rules live in `skills/handback/areas/chinese.md`).
3. **Downward-only skill DAG**: skill dependencies must remain acyclic; reference sibling skills with `/name` slash notation; never add hard dependencies on external repos.
4. **Synced shared output principle**: keep `contexts/shared-output-principle.md` synced into all non-`handback` skills via `python3 scripts/sync-shared-output.py`.
5. **Explicit scaffolds, zero hidden hacks or private leaks**: never introduce hidden prompt tricks, repo-specific catch-all wrappers, private paths (`/Users/...`), or internal project names into public skills.
6. **Synchronized manifests**: keep `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, and `.agents/plugins/marketplace.json` aligned on version, description, and keywords.
7. **Verify before claiming done**: run `python3 verify/check.py` before finalizing any change.

## Layout, commands & gotchas

- **Directories**: `skills/` (canonical EN pack, 11 skills), `skills-zh/` (ZH mirror), `contexts/` (durable repo docs), `scripts/` (packaging & sync), `verify/` (deterministic checks), `assets/` (brand SVGs).
- **Fast check (< 1s)**: `python3 verify/check.py`
- **Sync shared output**: `python3 scripts/sync-shared-output.py`
- **Build AGY bundle**: `python3 scripts/build-agy-plugin.py`
- **Git gotcha**: local developer machines may hold untracked personal symlinks inside `skills/` and git-excluded notes under `.local/`. Stage files explicitly; never run `git add skills/` or `git add -A` blindly.
