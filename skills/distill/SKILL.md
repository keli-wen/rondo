---
name: distill
description: Distill durable improvements from a completed session, trajectory, PR review, feedback wave, or recurring bug back into the right layer — preventing recurrences in code/checks, persisting settled decisions and axioms into contexts/ (while deleting superseded prose), or refining skills. Use for /distill, "reflect on this", "distill lessons", "prevent this from recurring", "file into contexts", or closing the A -> B -> A' loop.
metadata:
  short-description: Distill sessions, bugs, and reviews into durable upgrades
---

# distill — compound real experience back into the repo

Turn raw experience — a finished session, a multi-session trajectory, a PR review, a batch of user feedback, or a recurring bug — into the **smallest high-leverage durable upgrade** in the right carrier, while discarding process noise and deleting superseded rules. **Finishing with zero proposed changes is a completely valid outcome.**

**Language**: write chat replies and proposals in the user's language; match the repository's existing language when editing repo files.

## What belongs in `/distill` (and what does not)

- **Use `/distill`** after work happens or defects surface: to trace why a failure slipped through, check sibling surfaces for the same pattern, extract non-hardcoded project axioms or decisions from a session, and route each durable finding to its single canonical home.
- **Do not use `/distill`** to question whether an active design direction is wrong mid-flight (use `/zoom-out`), or to run a repo-wide structural or contract audit (use `/arch-doctor` or `/adlc-doctor`).
- **No prerequisite gate**: a repository does not need `contexts/` or `AGENTS.md` to investigate why a bug recurred across four screens or to distill a settled decision.

## Workflow

### 1. Gather evidence and strip noise

- **Verify claims against live code and records**: spot-check reported bugs, review findings, or session takeaways against actual source files and history. Drop false positives, one-off typos, and transient details (SHAs, temporary counts, single-case quirks).
- **Check sibling surfaces when investigating a failure**: a defect in one page, handler, or workflow often repeats elsewhere. Inspect parallel modules or workflows (using `/fan-out` Explore/Review mode if the blast radius is wide and user-confirmed) to tell an **isolated one-off** from a **recurring class**.
- **Separate durable signal from process noise**: keep only insights that will genuinely change future agent or human decisions. If nothing durable survives, say so cleanly and stop.

### 2. Route each durable finding to the highest effective carrier

Never default to piling more prose into `AGENTS.md`. Route each finding to the strongest carrier that actually fits its nature:

1. **Prevent in code, types, or behavioral checks (mechanical invariants)**: when a recurring mistake comes from leaky boundaries, duplicated logic, or illegal states, eliminate it through a single canonical interface, stronger types, or a focused behavioral regression test. **The moment code or a check reliably enforces a rule, delete any redundant prose rule covering the same mistake** — never keep both.
2. **Persist durable decisions, specs, and project axioms (`references/placement.md`)**: for irreducible human judgments — domain rules, architecture decisions, UX/aesthetic axioms, or why a trade-off was chosen — distill the underlying **principle** (never hardcoded example hashmaps or brittle regex lists) and file it into its single canonical home (`contexts/` or root contract). **Overwrite or delete superseded conclusions in the same change**; never append contradicting history.
3. **Refine an existing skill or workflow**: when the friction is a repeatable agent-collaboration failure (e.g., biased dispatch, missing verification surface), propose a tight edit to the relevant skill rather than adding a repo-specific workaround.

### 3. Weigh cost honestly (no default "bold refactoring" bias)

Refactoring code is cheap to generate, **not** cheap for humans to review, verify, and comprehend. Before proposing a refactor or new check:
- Compare **recurrence cost** against **review, comprehension, and maintenance cost**.
- Prefer small, targeted structural fixes over sweeping rewrites unless the current shape is actively causing repeated failures.
- Skip brittle regex/text linters, hardcoded numeric budgets, and narrow mock tests that drift or invite reward hacking.

### 4. Propose cleanly and confirm before acting

Present findings grouped by destination (**Prevent in code/checks** · **Persist & prune docs** · **Refine skills** · **Dropped as noise**), citing verified evidence (`file:line`, commit, or session moment) and noting every outdated rule slated for deletion. Wait for explicit user confirmation before editing files, opening issues, or committing.

## Rules

- **Zero minimum output**: never invent rules, abstractions, or issues to justify running `/distill`.
- **Anti-hardcode discipline**: distill axioms and heuristics, not case-specific example lists.
- **Write new = delete old**: every durable write or check upgrade explicitly retires the stale prose it replaces.
- **Read-only on first pass**: confirm with the user before mutating repo files, filing external issues, or running git commits/pushes.
- **Dependency direction**: Layer 1 skill; may use `/fan-out` (Explore/Review mode) for wide sibling-surface verification; never invokes user-facing mode skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
