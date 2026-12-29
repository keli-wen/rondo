# adlc-doctor: deep

Read this — together with `references/contracts.md` — when refactoring always-on agent instructions and repository ADLC contracts into a concise, progressive-disclosure layout backed by durable context docs. Every real rule must survive the move — trimming means relocating detail, not erasing institutional memory.

## 1. Parallel Read-Only Diagnostic Fan-Out

For any non-trivial repo (multiple contracts, `contexts/`, or executable flows), load `/fan-out` and run up to three independent read-only auditors in parallel before editing files (collapse into a single pass only for tiny repos with a lone entry file):

1. **Entry & Routing Auditor**:
   - Resolve symlinks (`AGENTS.md -> CLAUDE.md`; count once, edit the real target, keep the symlink intact) and record baseline `wc -l -c`.
   - Locate the repo's durable context system (`contexts/CONTEXT_MAP.md`, `docs/`, `.agents/skills/`) and grep inbound `#anchor` or section references to `AGENTS.md` / `CLAUDE.md` so nothing is stranded.
   - Audit `.agents/skills/` and `.claude/skills/` for **kitchen-sink project router skills** (e.g. `<repo>-dev` wrappers bundling deploy, review, UX, and domain rules behind 3–4 hops of indirection); schedule them for lossless dissolution into root ADLC contracts + `verify/README.md` + `contexts/`, keeping `.agents/skills/` strictly for reusable capability or framework skills.
   - Classify every block of the entry file into `keep always-on`, `route by scenario`, `migrate to <owner>`, or `candidate delete` (no-op prose, generic platitudes, or rules already enforced by code/types/linters — never delete silently; for contested rules where team members disagree on whether the rule still changes model behavior, suggest a targeted with-vs-without check on a real repo task).
2. **ADLC Cross-Contract & Flow Coherence Auditor (`references/contracts.md`)**:
   - Audit existing root contracts (`AGENTS.md`, `WORKFLOW.md`, `REVIEW.md`, optional `SIMPLIFY.md`, optional `DESIGN.md`) and executable workflows (workflow scripts, CI checks, hooks, test-index scripts) as a coupled system.
   - Flag **role leakage, gate conflation & whack-a-mole traps**: tiered dispatch tables, round caps, or DAG routing inside `REVIEW.md` (move to `WORKFLOW.md`); `WORKFLOW.md` lumping fast preview iterations into heavy PR/merge gates, queueing authorized pure ops/secret unblocking behind code-change pipelines, or allowing `>= 3` open-ended review rounds without **Critic/Judge separation + `1 + 1` Scope-Frozen convergence**; `REVIEW.md` lacking a real-incident `BLOCKER` floor, an explicit non-`BLOCKER` mute list (banning test-purity and multi-condition rare-edge `BLOCK`s), or a `SIMPLIFY.md` subtraction exit; reviewer-mode hardcoding inside test-index scripts; functional product bans disguised as `SIMPLIFY.md` style rules.
   - Preserve high-signal repo review priors, **anti-bikeshedding scope exclusions**, and **diff-transition checks** (**Test Adequacy & Tier Fit** — regression assertion presence and unit-vs-E2E tier discipline) self-contained inside `REVIEW.md` rather than scattering them into `contexts/` or misclassifying them as `verify/` duplication.
   - Run the **4-probe scenario walkthrough** in `references/contracts.md` §3 (trivial `T0` leaf edit, governance/auth contract edit, leaf vs. milestone slice, simplifier vs. compatibility invariant) to catch polarity clashes (agent ping-pong) and drift between prose contracts and executable control flow.
   - Respect file minimality: split root files only when distinct readers or triggers exist; never create boilerplate files to check off a list.
3. **`verify/` Harness Auditor (proportional to repo maturity)**:
   - Separate the **Raw Verify Layer** (clean physical layout + fast execution primitives) from the **Dynamic Routing Layer** (instruction + in-context learning, never brittle routing scripts or prose `VERIFY.md`):
     1. **Source-mirroring layout & always-latest naming**: organize suites to mirror source architecture (e.g., `verify/<subsystem>/{frontend,backend,shared,e2e}/<module>/`) rather than flat `test/` dumps or stage-hardcoded (`gate/`/`preview/`) folders. Retire `v1-`/`v2-` version prefixes, ticket suffixes (`*-123.test.*`), and `Round N` append-only monoliths — tests describe the **latest** system behavior.
     2. **Instruction-driven precision routing (no `run all`, no regex routers)**: retire hand-maintained filename inventory tables and fragile regex/AST test-router scripts. Expose raw primitives per runtime pool and anchor targeted test selection in `AGENTS.md` + `verify/README.md` (with explicit blind spots), relying on the 1:1 directory mirror and agent judgment instead of blind `run all`.
     3. **Runtime isolation & fast feedback**: split pure/DOM pools from heavy DB/worker/browser pools, avoid cold schema migrations per file, isolate ports/state across worktrees, cut paid external network calls by default, and share typed `fixtures/` builders.
     4. **Authoring hygiene via `verify/RULES.md` + exemplars + automation**: codify test-writing standards (always-latest naming, behavior over `?raw` source-text matching, lightest pool) in `verify/RULES.md` (linked from `WORKFLOW.md`), reinforce them by cleaning existing exemplars for in-context learning, and leave drift checks to periodic automation — **never** propose brittle pre-commit filename or line-count regex ratchets.

## 2. Reconcile & Confirm Controversial Cuts

Integrate the diagnostic findings before mutating files:
- If two active rules genuinely contradict each other or if any rule is slated for deletion, confirm the resolution with the user first before mutating files.
- Assign single-writer file ownership so migrations never collide on the same target doc.

## 3. Execute the Lossless Migration

1. Move or merge all **Migrate** blocks into their canonical owners (`contexts/`, `WORKFLOW.md`, `REVIEW.md`, etc.) *before* shrinking the entry file. Check existing domain docs first before creating new files.
2. When cleaning sibling contracts, enforce the precedence chain (`AGENTS.md > verify/ > REVIEW.md > DESIGN.md > SIMPLIFY.md`) and add explicit applicability conditions where subtraction/mute rules touch backward-compatibility or safety guards.
3. Register newly created context docs in `CONTEXT_MAP.md` (or equivalent) and rewrite the always-on entry file into four compact sections (`< 100–120 lines` and `< 8 KB`):
   1. Repo identity (2–3 lines) + one-sentence progressive-disclosure note.
   2. **Scenario routing** (3–4 compact clusters by how work starts, never one flat mega-table).
   3. **Global invariants** (numbered, high-consequence, 5–7 bullets max).
   4. **Directory map, essential commands & runtime gotchas** (kept well above any harness truncation threshold).

## 4. Fresh-Context Lossless & Coherence Verification

Do not self-grade a large migration in the authoring context alone. Spawn a **fresh-context read-only verifier subagent** given the pre-migration baseline, `git diff`, and `references/contracts.md`:

- **Lossless rule check**: verify section-by-section that every active constraint, exception, and gotcha from the original files has a single reachable home (or appears in the explicit deletion list).
- **Cross-contract & link check**: confirm every relative path/anchor exists on disk, run the repo's doc or context validator if present, and confirm zero unresolved conflicts across the 4 scenario probes.
- **Report**: show before → after `lines / bytes` delta, the migration map, cross-contract conflict fixes, explicit deletions with reasons, and the independent verifier result. Do not commit or push.
