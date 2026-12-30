---
name: grill-me
description: Low-friction plan alignment before building — resolves facts and low-cost details autonomously, delegates visual or behavioral forks to /prototype, and surfaces only decisions that materially change direction, cost, or irreversibility. Use for /grill-me, "anything left to confirm", "stress-test this plan", or aligning on a non-trivial change before implementation.
metadata:
  short-description: High-signal plan alignment before building
---

# grill-me — align only on decisions that matter

Sharpen a plan until you and the user share the same understanding — while spending as little of the user's attention as possible. The goal is **not** to exhaust every branch of a decision tree; the goal is to resolve everything you safely can yourself and put only genuine human trade-offs in front of the user.

Adapted in part from `grilling` in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT), rebuilt around repository context grounding, empirical prototyping, and minimal human attention cost.

**Language**: mirror the user's language.

## Core discipline: handle what you can, escalate only what changes direction

Before asking the user anything, sort every open question into four buckets:

1. **Verifiable facts** (repo files, contracts, git state, library behavior) → look them up yourself. Never ask the user a question the codebase or docs can answer.
2. **Visual, UX, or empirical forks** (layout feel, interaction density, timing, ambiguous behavior that cannot be judged well in prose) → do **not** interrogate the user in abstract Q&A. Propose or run `/prototype` to produce something observable they can react to directly.
3. **Low-cost, reversible implementation details** → choose a clean default, state it briefly as an assumption, and move on.
4. **Direction-changing human decisions** (product intent, scope/cost trade-offs, irreversible data/API commitments, genuine ambiguity between competing user values) → these are the only questions you put to the user.

**Zero questions is a valid, often ideal outcome.** If context and repo evidence already settle the direction, state your concise understanding and recommended defaults and ask for a go-ahead instead of manufacturing questions.

## Steps

1. **Ground in repo truth (without blindly obeying stale docs)**: read relevant `contexts/` and active repo contracts (`AGENTS.md`, `WORKFLOW.md`, `REVIEW.md`, `DESIGN.md`, `verify/README.md`). Cite what is already settled so you never re-ask it — **and explicitly flag any doc that appears stale or contradicts current code or the user's current intent** rather than silently inheriting outdated constraints.
2. **Ask only high-leverage questions**:
   - Rank remaining human decisions by whether the answer changes the plan's direction; follow dependency order within a branch.
   - Ask one question at a time when later questions depend on the answer; batch only genuinely independent small confirmations (never dump a wall of questions).
   - For each question, give your **recommended answer**, what it rests on, and **what would flip it**. Do not attach uncheckable confidence percentages.
   - When the user's answer overturns your recommendation, explicitly retire the old assumption and note its downstream impact instead of defending it.
   - Narrow ambiguous terms inline when two readings would produce different implementations.
3. **Stop as soon as direction is clear**: once no remaining question would change the plan's direction, stop grilling. Name what was intentionally left to sensible defaults or deferred.
4. **Close cleanly — do not mutate repo docs silently**: present the sharpened plan, key defaults, and any `/prototype` forks to run first. Ask explicitly whether the user wants to start implementing or persist the settled decisions with `/distill` — never silently edit `contexts/` mid-discussion.

## Rules

- Do not start implementing until the user confirms shared understanding.
- Interactive only: if running in CI, a headless loop, or a non-interactive background job, refuse and say why.
- **Dependency direction**: Layer 1 skill; may recommend or invoke `/prototype` for empirical/visual forks; never invokes user-facing mode skills or edits `contexts/` without explicit user confirmation.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
