# Context Map

Registry of durable repository context documents in `keli-wen/rondo`. Skills such as `/adlc-doctor`, `/grill-me`, `/fan-out`, and `/distill` use this file to locate canonical owners and avoid duplicate sources of truth.

## Placement rules (for `/distill`)

1. **One fact, one home (write new = delete old)**: before creating a new document, check the registry below. Update or replace an existing owner and remove superseded rules instead of duplicating them.
2. **Match carrier to decision type**:
   - Always-on identity, high-consequence global invariants, and one-hop routes → `AGENTS.md` (keep `< 120 lines` and `< 8 KB`).
   - Repo architecture, skill authoring contracts, shared principles, and durable design decisions → `contexts/<topic>.md` (register below in the same change).
   - Runnable verification commands, costs, and blind spots → `verify/README.md` (paired with executable scripts in `verify/`).
   - Skill behavior changes → edit `skills/<skill>/` and mirror into `skills-zh/<skill>/`.
3. **Naming & hygiene**: lowercase kebab-case filenames (`<topic>.md`), English prose (matching the repo's primary docs), zero private project names or local machine paths.
4. **Proportionality**: Rondo is a lightweight skill-pack repository; do not spawn separate root `WORKFLOW.md`, `REVIEW.md`, `SIMPLIFY.md`, or `DESIGN.md` files unless distinct readers and triggers emerge.

## Document registry

| Path | Status | Owns | Read when |
|---|---|---|---|
| [`contexts/adlc-architecture.md`](./adlc-architecture.md) | Active | Rondo's 11-skill architecture (`H` Interaction · `B` Execution · `A` Repo Foundation · `A'` Compound Back), deletion ownership, and 5-function repo contract model | Updating positioning, README framing, overview diagrams, or proposing a new skill |
| [`contexts/skill-contracts.md`](./skill-contracts.md) | Active | Frontmatter schema, bilingual parity, downward DAG, shared output sync, slash & load-on-use conventions, anti-leak checks, and PR review checklist | Creating, refactoring, or reviewing any file under `skills/`, `skills-zh/`, or plugin manifests |
| [`contexts/shared-output-principle.md`](./shared-output-principle.md) | Active | Canonical EN and ZH human-facing output block synced into all non-`handback` skills via `scripts/sync-shared-output.py` | Updating baseline human-facing communication rules across Rondo |
