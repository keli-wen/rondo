---
name: fan-out
description: Dispatch independent subtasks to multiple subagents with explicit mode separation — Explore (prior-free divergence), Execute (shared-contract implementation), and Review (isolated scrutiny) — after checking that fan-out is actually justified. Use for /fan-out, "multi-agent this", "fan out", or genuinely independent parallel subtasks.
metadata:
  short-description: Mode-aware multi-agent dispatch (Explore / Execute / Review)
---

# fan-out — right-sized, mode-aware multi-agent dispatch

Turn the current task into a coordinated multi-agent run — **only when fan-out actually pays**, and **strictly matching the dispatch mode to the task**. Mixing exploratory divergence with pre-decided implementation constraints is the fastest way to flatten strong models into lookalike outputs.

**Language**: mirror the user's language.

## Gate: is fan-out justified?

Multi-agent runs multiply token cost and introduce handoff loss.

1. **Exhaust a single clean context first.** Clearer instructions, narrower reads, or a focused single-agent pass beats premature parallelism.
2. **Fan out only on real signals**: the information space is wider than one context (multi-source research, multi-package audits), independent options need genuine divergence without cross-contamination, or disjoint files/worktrees can execute safely in parallel.
3. **When unsure, stay single-agent.** Start simple; split only when independence is clear.

## Choose the dispatch mode (never mix Explore and Execute rules)

| Mode | What the orchestrator passes | What the orchestrator MUST isolate |
|---|---|---|
| **Explore** (design options, UX directions, wide research, competing hypotheses) | User's original goal, verified facts, real constraints, and evaluation criteria | Your own preferred solution, specific layout/API prescriptions, sibling candidates' outputs, unconfirmed assumptions, and unconfirmed legacy demos |
| **Execute** (parallel implementation after design is settled) | Already-confirmed design, fixed cross-cutting interfaces, data structures, naming, exact file ownership, and acceptance criteria | Unrelated discussion noise and superseded drafts |
| **Review** (independent code/design review or verification) | Original requirements/issue, actual artifact/diff, repo `REVIEW.md`, and acceptance criteria | Author's self-assessment, persuasive diff commentary, and prior-round reviewer anchoring |

> **Why this split matters**: Locking cross-cutting structure upfront is essential in **Execute** mode so parallel writers stay compatible, but fatal in **Explore** mode because it pre-decides the design and reduces frontier models to skinning the orchestrator's template. Even with a neutral prompt, if an unconfirmed legacy demo in the shared workspace would anchor explorers, control or explicitly mark what is off-limits as a prior.

## Steps

1. **Decompose along context coupling, not stage.** Cut where shared context is minimal (distinct sources, packages, call sites, or independent review axes). Never split a tightly coupled feature into "one agent codes, one writes tests, one writes docs" — that cuts across peak coupling.
2. **Read the matching playbook before dispatching**:
   - Research / investigation → `references/research.md` (Explore mode; single-context first, fan out only across genuinely distinct angles)
   - Parallel implementation → `references/implement.md` (Execute mode; discover full list first, fix shared contracts upfront, isolate worktrees)
   - Independent review / audit → `references/review.md` (Review mode; split by independent dimensions, then adversarially verify candidate blockers)
   - Design exploration → Explore mode: 2–3 genuinely independent explorers given the exact same prior-free problem brief (do **not** assign artificial personas or prescribe layouts unless the user explicitly asks for specific lenses); candidates stay blind to each other until synthesis
   - Debugging → parallel falsification: each agent tests and tries to refute a distinct hypothesis against real evidence
   - **Single verification budget (inherit, never stack)**: if an outer orchestrator or `WORKFLOW.md` already declares the verification tier, inherit it rather than stacking redundant verifiers.
3. **Write crisp spawn contracts**: explicit objective, inputs by reference (paths/issues/URLs for durable state; inline only unpersisted conversation delta), expected output shape, boundaries, and effort proportionate to complexity. Escalate to `/handoff` only when ownership transfers to a long-lived session/branch.
4. **Fresh vs. resume discipline**: resume an existing subagent for cheap local continuity (small follow-up edits on its existing checkout/state). Start a **fresh** subagent — carrying the original brief, current diff/state, and failure summary — when retrying after failed attempts (to clear sunk-cost context pollution) or when running an independent final re-review.
5. **Integrate critically**: treat every subagent output as an unverified claim, not fact. Hunt for cross-agent contradictions, verify key findings against primary files/runs yourself, and synthesize one coherent conclusion stating explicit coverage (what was checked, what was skipped).

## Rules

- **Never leak solution priors in Explore or Review mode; always lock shared contracts before Execute mode.**
- State coverage explicitly — never silently truncate or drop slices.
- Subagent-to-orchestrator returns keep full structured evidence (paths, quotes, commands); apply human-facing compression only when reporting to the user.
- **Dependency direction**: Layer 3 skill; may use `/handoff` for stateful ownership transfers; never invokes user-facing mode skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
