---
name: zoom-out
description: Step back from the current implementation to re-examine the goal, hidden assumptions, problem framing, and standard industry concepts — without defaulting to a rewrite. Use for /zoom-out, "step back", "are we solving the wrong problem", "we tried N times and it still feels off", or when struggling to name a concept in standard engineering terms.
metadata:
  short-description: Step back to question framing and assumptions
---

# zoom-out — question the problem before another patch

Stop patching inside the current frame. Temporarily set the current implementation aside and ask whether we are solving the right problem, carrying a hidden broken assumption, or reinventing a standard concept under a fuzzy local name.

**Language**: mirror the user's language.

## When this earns its keep

- Repeated fixes or iterations keep feeling awkward, brittle, or off-target.
- A design is growing extra layers or special cases and you suspect the underlying framing is wrong.
- You have a strong intuition about what is wrong or what you want, but lack the standard industry vocabulary or prior art to think cleanly about it.

## How to think (pure diagnosis, zero refactoring bias)

1. **Isolate from the current implementation.** Do not defend existing code or assume the current architecture must stay. Ask what outcome the user actually needs if starting from scratch with what we know now.
2. **Hunt the shared hidden assumption.** When multiple attempts missed the mark, write down the one implicit premise those attempts shared (for example, assuming the primary object is a chat thread when users actually return to an artifact, or assuming a rule must be enforced in prose when the data shape allows illegal states). Ask what concrete observation would look different if that premise were false.
3. **Ground fuzzy concepts in standard prior art when helpful.** If the friction comes from homegrown terminology or an unnamed system-design problem, name the accurate standard industry term(s), explain what carries over and where the analogy breaks, and point to proven patterns instead of inventing a bespoke abstraction. Do not dump a long glossary when one accurate term settles it.
4. **Stay honest about staying put.** Finding that the current direction is actually sound — and only needs a targeted local fix — is a completely valid outcome. Never manufacture a grand redesign to justify invoking this skill.

## Output shape

Keep it crisp and non-prescriptive (do not force rigid templates):

- What real outcome matters here.
- The key assumption or framing mismatch (if any) and how the direction changes if it does not hold.
- Standard industry framing or prior art, only when it genuinely clarifies the choice.
- What concrete evidence, observation, or cheap experiment would settle the direction.

## Rules

- **Read-only by default**: do not edit files, open issues, or start refactoring.
- **No default refactoring bias**: proposing no rewrite — or proposing a tiny experiment before deciding — beats proposing a large refactor.
- **Dependency direction**: Layer 1 thinking skill; invokes no other skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
