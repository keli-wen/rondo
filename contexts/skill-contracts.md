# Skill Authoring & Review Contracts

Standards for creating, editing, and reviewing skills in `keli-wen/rondo`.

## 1. File layout & frontmatter

- Canonical English skills live in `skills/<skill-name>/SKILL.md` with optional `references/`, `areas/`, `assets/`, and `scripts/` subdirectories.
- Every skill in `skills/` must have an exact structural mirror in `skills-zh/<skill-name>/` (same skill name, same relative filenames).
- Every `SKILL.md` begins with YAML frontmatter containing:
  - `name`: exact match to directory name (lowercase kebab-case).
  - `description`: concise trigger description covering what the skill does and when to invoke it (front-load triggers; avoid redundant synonym bloat).
  - `metadata.short-description`: brief summary phrase (`< 65` characters).

## 2. Structural invariants

1. **Monolingual packs**: `skills/` is pure English; `skills-zh/` is pure Chinese. Exception: `skills/handback/areas/chinese.md` ships inside the English pack so Chinese-writing rules work without installing `skills-zh/`.
2. **Slash convention**: inside skill prose, always write sibling skill invocations in `/name` form (`/grill-me`, `/distill`). Use bare inline code for files, directories, JSON fields, and shell commands. Upstream attributions stay bare (e.g., `grilling` in `mattpocock/skills`).
3. **Load-on-use**: whenever an orchestrating skill invokes `/name`, it loads the full `SKILL.md` rather than acting from a one-line summary.
4. **Synced shared output principle**: every non-`handback` skill in `skills/` and `skills-zh/` embeds the canonical block from `contexts/shared-output-principle.md` between `<!-- shared-output:start -->` and `<!-- shared-output:end -->` so standalone single-skill installs inherit human-facing output hygiene with zero runtime cross-skill dependency. Sync with `python3 scripts/sync-shared-output.py`.
5. **Downward-only acyclic DAG**:
   - Layer 0: `rondo` is an explicit, task-scoped entry point. Its bilingual routing tables list every other skill. Read-only skills answer the user's request directly and stop. No skill calls back into the entry point.
   - Layer 1: `adlc-doctor`, `arch-doctor`, `automation`, `distill`, `grill-me`, `zoom-out`
   - Layer 2: `prototype`
   - Layer 3: `fan-out`
   - Layer 4: `handoff`
   - Layer 5 (explicit human-interface layer): `handback`
   - One-shot / read-only (outside the call chain): `just-ask`, `teach`
6. **Single verification budget**: outer orchestrators (`WORKFLOW.md`, executable flows) declare the verification tier; inner dispatchers (`fan-out` and its playbooks) inherit that tier and never stack redundant default verifiers.
7. **No cross-repo hard dependencies**: the agent-skills spec has no dependency resolver. Either stay self-contained or vendor small MIT-licensed engines with explicit attribution.
8. **Zero private leaks**: never reference private repo names, personal filesystem paths (`/Users/...`), or internal-only tooling paths (e.g. `.cospan/`) in public skills or docs.

## 3. Packaging & manifest synchronization

All four manifests must stay synchronized whenever version, description, or keywords change:
- `.claude-plugin/plugin.json`
- `.claude-plugin/marketplace.json`
- `.codex-plugin/plugin.json`
- `.agents/plugins/marketplace.json`

## 4. Lightweight PR review rubric

Because `verify/check.py` already enforces JSON validity, EN↔ZH file parity, shared-output sync, frontmatter fields, private-leak scans, link resolution, SVG XML well-formedness, AGY packaging, and `AGENTS.md` size budget, reviewers focus on what scripts cannot prove:

- **Removed commands** — List each removed or renamed skill, the reason, and where its behavior went. If a capability is lost, say so explicitly. Manual invocation counts alone miss the ongoing value of recurring tasks.
- **Semantic EN↔ZH fidelity**: does `skills-zh/` preserve every invariant, edge case, and boundary of `skills/` in natural Chinese? Compare allowed actions for the same request across both languages (for example, neither version of `/handoff` should infer permission to push).
- **Cross-skill coherence**: does an edit in one skill (or reference playbook) contradict another skill's contract (e.g., Explore vs. Execute dispatch isolation, verification budgets, authorization boundaries, carrier ownership)?
- **Readout clarity**: is every new rule concrete, axiomatic, and free of brittle numeric micromanagement or marketing antithesis?
- **Visual verification**: when SVGs change, were rendered previews checked for clipping, overlap, and light/dark legibility?
