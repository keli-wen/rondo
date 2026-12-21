# adlc-doctor: ADLC Repository Contracts

Read this when diagnosing, scaffolding, or refactoring top-level repository contracts alongside `AGENTS.md` / `CLAUDE.md`.

## 1. Separate five functions, not five mandatory filenames

An agent-native repository stays coherent through **transparent, auditable scaffolds** — never hidden prompt hacks — where five decisions never compete across multiple sources of truth:

1. **What behavior and invariants hold** (`AGENTS.md` + `contexts/`)
2. **When to check, how deeply, and when to stop** (`WORKFLOW.md` + executable workflow scripts / CI flows)
3. **What produces reproducible evidence** (`verify/` + `verify/README.md`)
4. **How a diff and its evidence map to `PASS` vs `BLOCK`** (`REVIEW.md`, optional `SIMPLIFY.md`)
5. **What UI/visual style governs user-facing surfaces** (`DESIGN.md`, optional when applicable)

Split a contract into its own root file **only when it has a distinct reader, trigger condition, or update cadence**. Never grade repository maturity by counting root markdown files: a CLI library needs no `DESIGN.md`, a small skill or docs repo may keep lightweight review rules inside `contexts/` instead of spawning a separate `REVIEW.md`, and a repo with three subtraction rules can keep them as a section inside `REVIEW.md` instead of spawning a tiny `SIMPLIFY.md`.

| Carrier | Primary reader & trigger | Owns | Evict (belongs elsewhere) |
| :--- | :--- | :--- | :--- |
| **`AGENTS.md` / `CLAUDE.md`** | Every human and agent on session start or resume | Repo identity, 5–7 high-consequence global invariants, grouped one-hop scenario routes, essential commands & runtime gotchas | Subsystem specs, full test menus, review tier matrices, round caps, historical ledgers |
| **`contexts/`** | Planner, coder, or reviewer touching a specific domain | Constructive module specs, architecture boundaries, backward-compatibility contracts, decision rationale (`CONTEXT_MAP.md` tracks ownership & status) | Ephemeral run state, unverified review comments, orchestration retry policy |
| **`WORKFLOW.md` & executable flows (CI / workflow scripts)** | Orchestrator / coordinator at intake, dispatch, merge, and release | **Tiered verification & review routing** by `(blast radius × stage / DAG node role)` — separating **fast preview iteration gates** (targeted check + build) from **PR/merge gates** (targeted `gate` + `smoke` + independent review), and **decoupling pure ops/config unblocking** (e.g., binding a preview secret) so 3-second fixes run immediately instead of waiting behind code-change chains. Also links test-authoring standards (`verify/RULES.md`), owns worktree parallelism, **Critic vs. Judge separation + `1 + 1` Scope-Frozen convergence** (matching `/long-horizon`'s single tactical retry), and human authorization gates | Domain rules copied from `contexts/`, test implementation details, hidden second policies inside role prompts |
| **`verify/` + `verify/README.md` (+ optional `verify/RULES.md`)** | Coder in the inner loop & when writing tests; orchestrator and black-box verifier at node exits | **Raw verification layer + instruction-driven routing**: clean source-mirroring test suites (e.g., separating fast pure/DOM `frontend` & `shared` pools from runtime/DB `backend` & browser `e2e` pools, always named by latest capability), isolated `smoke`/CUJ sandboxes & typed `fixtures/`, `verify/README.md` (fast targeted commands, isolation, what each proves, **explicit blind spots**, and an instruction table mapping changed surfaces to target paths instead of `run all`), and `verify/RULES.md` (always-latest naming, behavior over source-text `?raw` matching, lightest pool) | Prose `VERIFY.md` restating script checks; orchestration stage names (`gate`/`preview`) baked into test directory paths; hand-maintained filename inventories, brittle regex/AST test-router scripts, filename/line-count regex ratchets, or hardcoded reviewer-dispatch tiers |
| **`REVIEW.md`** | Fresh-context reviewer on dispatch; coder on lightweight pre-submit self-check | **Self-contained repo calibration & adjudication rubric**: repo/domain-specific failure modes, **deterministic real-incident `BLOCKER` floor** (reproducible data loss, auth/PII leak, runaway spend, unindexed scan, or main-path crash/spec break), **explicit non-`BLOCKER` mute & anti-bikeshedding list** (generated files, linter details, subjective visual spacing/tonal tweaks, test-fixture purity/offset pedantry, and multi-condition rare hypotheticals), **diff-transition checks** scripts cannot prove (backward compatibility, hollow tests, **test adequacy & unit-vs-E2E tier fit**, cross-boundary drift), **Scope-Frozen delta re-check rule** (verify only prior `BLOCKER`s and direct regressions), and a **linked `SIMPLIFY.md` subtraction exit** (delete/narrow non-core complexity that breeds edge cases rather than stacking patches) | Tiered dispatch tables, how many agents/rounds to run, model choice, merge sign-off rules, step-by-step "how to read a diff" tutorials |
| **`SIMPLIFY.md`** *(optional)* | Read-only simplifier pass or coder cleanup pass before PR | Behavior-preserving Occam's Razor criteria: unrequested abstractions/wrappers to cut, explicit **applicability conditions** (what guards may be removed vs. what compatibility branches must stay), and "pass immediately when already lean" | Product/functional bans (belong in domain specs or `REVIEW.md`), line-count quotas, unverified edits (applying deletions is a new code change that must re-pass `verify/`) |
| **`DESIGN.md`** *(optional)* | Designer/coder *before* UI edits; visual QA before delivery | Project UI guidance, visual/interaction style, responsive layout, and copy/terminology hygiene | Backend architecture, review scheduling, non-UI engineering rules |

---

## 2. Why `REVIEW.md` exists even when rules are front-loaded

Preventable constraints belong upfront: global red lines in `AGENTS.md`, constructive module contracts in `contexts/<module>.md` (loaded when touching that module), and a concise `REVIEW.md` (`< 60 lines`) is cheap enough for a coder to skim before submitting. Independent review still earns its keep on medium/high-risk changes because a coder's working memory after a long implementation run suffers from authoring bias and tunnel vision, and because tests can share the same mistaken assumption as the implementation.

Keep `REVIEW.md` **calibrate-only, not procedural**:
- Frontier models already know how to inspect code; do not teach generic code-review mechanics.
- Keep the repo's handful of high-signal domain review priors **self-contained inside `REVIEW.md`** rather than scattering them across `contexts/` — many lightweight `/review` harnesses read only `AGENTS.md` + `REVIEW.md` + `git diff`.
- Move all **when/who/how-many-rounds** routing out of `REVIEW.md` and into `WORKFLOW.md` (and executable workflow scripts), scaling effort by **both** surface risk and stage / DAG position (reversible leaf slice or fast preview iteration vs. high-fanout contract cut-point vs. PR/milestone merge), and decoupling authorized pure ops/config fixes from code-change pipelines.
- **Guard against frontier-model review whack-a-mole**: under binary `PASS / BLOCK` pressure, high-reasoning critics routinely elevate test-fixture purity nitpicks and 3-condition rare hypotheticals into `BLOCKER`s, provoking complex defensive patches that spawn fresh R2/R3 edge cases. Defuse this across two owners: `REVIEW.md` enforces a real-incident `BLOCKER` floor, an explicit non-`BLOCKER` mute list, and a **delete-over-patch** subtraction exit (`SIMPLIFY.md`), while `WORKFLOW.md` separates Critic (advisory evidence) from Judge (orchestrator immediate triage) and caps convergence at **1 initial review + at most 1 Scope-Frozen delta re-check** (aligned with `/long-horizon`'s single-rewrite rule — never 3-round ping-pong).
- **Preserve diff-judgment blind spots in `REVIEW.md`**: passing `verify/` scripts prove existing tests pass, not that a logic fix added a fast unit regression assertion or avoided misfiling pure state/copy checks as slow browser E2E. Keep **Test Adequacy & Tier Fit** and **Anti-Bikeshedding Scope Exclusions** in `REVIEW.md` rather than misclassifying them as `verify/` duplication.

---

## 3. Precedence & cross-contract conflict audit (anti-ping-pong)

When rules across files pull in opposite directions (for example, `SIMPLIFY.md` urges deleting fallback branches while `AGENTS.md` or `REVIEW.md` mandates legacy JSON backward compatibility), agents fight each other across rounds. Enforce two safeguards:

1. **Explicit precedence hierarchy**:
   `AGENTS.md (hard invariants) > verify/ (executable truth) > REVIEW.md (correctness & domain safety) > DESIGN.md (UI style) > SIMPLIFY.md (code subtraction)`
   Every subtraction or style rule must state its **applicability boundary** (e.g., *"remove duplicate null checks on in-process validated types, but preserve backward-compatible parsers for persisted historical records"*).

2. **Scenario walkthrough equivalence check (run in `adlc-doctor deep`)**:
   Test the repo's contract set and executable flows (workflow scripts, CI checks, hooks) against four concrete probes and flag any divergence with exact `fileA:line` vs `fileB:line`:
   - **Probe 1 — Trivial leaf edit (`T0` / typo / copy tweak)**: Does `WORKFLOW.md` skip independent review, and does the executable flow/script actually short-circuit instead of spawning reviewers unconditionally?
   - **Probe 2 — Governance / contract edit**: If an agent edits `WORKFLOW.md` or `AGENTS.md` authorization rules, do path classifiers or coordinator rules avoid waiving it as a low-risk doc edit?
   - **Probe 3 — Leaf slice / preview iteration vs. PR / milestone merge**: Does `WORKFLOW.md` keep intermediate leaf slices and fast preview pushes lightweight (targeted checks + build, with pure ops/secret unblocking run immediately upfront) instead of forcing full-suite runs or `REVIEW.md` gates before every preview iteration — and if any helper script exists, does it avoid hardcoding reviewer dispatch?
   - **Probe 4 — Simplifier vs. safety/compatibility invariant**: Could any broad rule in `SIMPLIFY.md` or `REVIEW.md` mute list instruct an agent to delete or ignore a guard required by `AGENTS.md` or `contexts/`?
