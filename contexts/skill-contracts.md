# Skill Authoring & Review Contracts

Standards for creating, editing, and reviewing skills in `keli-wen/rondo`.

## 1. File layout & frontmatter

- Canonical English skills live in `skills/<skill-name>/SKILL.md` with optional `references/`, `assets/`, and `scripts/` subdirectories.
- Every skill in `skills/` must have an exact structural mirror in `skills-zh/<skill-name>/` (same skill name, same relative filenames).
- Every `SKILL.md` begins with YAML frontmatter containing:
  - `name`: exact match to directory name (lowercase kebab-case).
  - `description`: concise trigger description covering what the skill does and when to invoke it.
  - `metadata.short-description`: brief summary phrase (`< 65` characters).

## 2. Structural invariants

1. **Monolingual packs**: `skills/` is pure English; `skills-zh/` is pure Chinese. Exception: `skills/handback/areas/chinese.md` ships inside the English pack so Chinese-writing rules work without installing `skills-zh/`.
2. **Slash convention**: inside skill prose, always write sibling skill invocations in `/name` form (`/ctx-grill`, `/to-ctx`). Use bare inline code for files, directories, JSON fields, and shell commands. Upstream attributions stay bare (e.g., `grilling` in `mattpocock/skills`).
3. **Load-on-use**: whenever an orchestrating skill invokes `/name`, it loads the full `SKILL.md` rather than acting from a one-line summary.
4. **Downward-only acyclic DAG**:
   - Layer 0: `long-horizon` (nothing invokes it)
   - Layer 1: `adlc-doctor`, `arch-doctor`, `automation`, `to-adlc`, `ctx-research`, `ctx-grill`
   - Layer 2: `fan-out`, `to-ctx`
   - Layer 3: `handoff`
   - Layer 4 (shared human-interface layer): `handback`
   - One-shot (outside the call chain): `just-ask`
5. **Single verification budget**: outer orchestrators (`long-horizon`, `WORKFLOW.md`) declare the verification tier; inner dispatchers (`fan-out` and its playbooks) inherit that tier and never stack redundant default verifiers.
6. **No cross-repo hard dependencies**: the agent-skills spec has no dependency resolver. Either stay self-contained or vendor small MIT-licensed engines with explicit attribution.
7. **Zero private leaks**: never reference private repo names, personal filesystem paths (`/Users/...`), or internal-only tooling paths (e.g. `.cospan/`) in public skills or docs.

## 3. Packaging & manifest synchronization

All four manifests must stay synchronized whenever version, description, or keywords change:
- `.claude-plugin/plugin.json`
- `.claude-plugin/marketplace.json`
- `.codex-plugin/plugin.json`
- `.agents/plugins/marketplace.json`

## 4. Lightweight PR review rubric

Because `verify/check.py` already enforces JSON validity, EN↔ZH file parity, frontmatter fields, private-leak scans, link resolution, SVG XML well-formedness, and `AGENTS.md` size budget, reviewers focus on what scripts cannot prove:

- **Semantic EN↔ZH fidelity**: does `skills-zh/` preserve every invariant, edge case, and boundary of `skills/` in natural Chinese? For changes to permissions, compare the actions allowed by both versions for the same request. For example, neither version of `/handoff` should infer permission to push from a handoff request alone.
- **Cross-skill coherence**: does an edit in one skill (or reference playbook) contradict another skill's contract (e.g., verification budgets, authorization boundaries, carrier ownership)?
- **Readout clarity**: is every new rule concrete, actionable, and free of micromanagement or marketing antithesis?
- **Visual verification**: when SVGs or `report-template.html` change, were rendered previews checked for clipping, overlap, and light/dark legibility?
