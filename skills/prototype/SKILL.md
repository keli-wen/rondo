---
name: prototype
description: Build an isolated, throwaway artifact to settle an unresolved UX, layout, state, or behavioral question through direct observation instead of abstract debate. Use for /prototype, "build a quick prototype", "let me preview options before building", or when prose discussion cannot settle how something should look or behave.
metadata:
  short-description: Isolated throwaway prototype for design decisions
---

# prototype — settle design questions by observing something real

You own the **decision**, not shippable code. A prototype exists to make an unresolved design, UX, interaction, or behavioral question observable cheaply before production code locks in the wrong shape.

**Language**: mirror the user's language.

## Three core principles

1. **Every prototype answers one specific unresolved question.** Name the exact decision before writing a line (which layout/navigation works at real density, how a state transition behaves, whether a timing/API approach holds up). If there is no open decision, build the real change directly instead of prototyping.
2. **Preserve only the real experience that affects judgment.** Match the medium to the question:
   - Reuse the repo's real design tokens, components, or realistic data density whenever those affect how the user will judge the experience;
   - Drop everything that does not affect the decision (persistence, full error matrices, backend plumbing, production test ceremony);
   - When comparing competing directions, make switching between variants effortless (for example, side-by-side views or a switcher in one preview) and surface internal state when state transitions are the point.
3. **Isolate from production and verify it yourself before handing back.** Never overwrite or tangle with production code — work in an isolated scratch directory, dedicated preview route, or separate throwaway branch. Run and inspect the prototype yourself (screenshots, interaction walkthrough, or real observed timing/output) before showing it; never hand back an unrun mock.

## Independent exploration without orchestrator priors

When exploring multiple genuinely different directions (especially with multiple subagents or models), use `/fan-out` **Explore mode**:
- Give each explorer only the user's original goal, real constraints, and evaluation criteria — **never** prescribe a specific layout, component tree, or visual style that collapses independent exploration into variations of the same template.
- Explicitly tell explorers whether an existing demo or layout is unconfirmed and may be discarded.

## Workflow

1. **Frame the decision**: state in one line what question the prototype answers and what observation will settle it.
2. **Build isolated & observable**: build the lightest throwaway artifact that preserves the judgment-critical experience.
3. **Verify on the real surface**: launch, drive the interaction or measure the behavior yourself, and capture concrete evidence (screenshots, observed output, or timing).
4. **Hand back the decision**: present the variants or findings, concrete tradeoffs, your recommendation, where the throwaway artifact lives, and state plainly that it is throwaway — production implementation follows only after the user picks a direction.

## Rules

- Never merge prototype code straight into production paths as if it were finished implementation.
- Leave clean cleanup notes (or remove temporary scratch artifacts when asked) without destroying evidence needed for the decision.
- **Dependency direction**: Layer 2 skill; may invoke `/fan-out` (Explore mode) for independent multi-variant exploration; never invokes user-facing mode skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
