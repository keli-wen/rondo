---
name: zoom-out
description: Step back from the current implementation to re-examine the goal, falsify hidden shared assumptions, look up established industry practice, and propose concrete fixes — without defaulting to a rewrite. Use for /zoom-out, "step back", "are we solving the wrong problem", "we tried N times and it still feels off", "how does the industry solve this", or when struggling to name a concept in standard engineering terms.
metadata:
  short-description: Step back to falsify assumptions and ground fixes in prior art
---

# zoom-out — question the problem before another patch

Stop patching inside the current frame. Temporarily set the current implementation aside and ask whether we are solving the right problem, carrying a hidden broken assumption, or reinventing a standard concept under a fuzzy local name.

**Language**: mirror the user's language.

## When this earns its keep

- Repeated fixes or iterations keep feeling awkward, brittle, or off-target.
- A design is growing extra layers or special cases and you suspect the underlying framing is wrong.
- You have a strong intuition about what is wrong or what you want, but lack the standard industry vocabulary or proven prior art to think cleanly about it.

## How to think (pure diagnosis + grounded options, zero refactoring bias)

1. **Isolate from the current implementation.** Do not defend existing code or assume the current architecture must stay. Ask what outcome the user actually needs if starting from scratch with what we know now.
2. **Hunt and falsify the shared hidden assumption.** When multiple attempts missed the mark, suspect the shared premise before writing another patch. Write down the one implicit sentence every failed attempt assumed (for example, assuming the primary object is a chat thread when users actually return to an artifact, or assuming a rule must be enforced in prose when the data shape allows illegal states). Name what concrete observation would look different if that premise were false — and if you can check it safely read-only (code, logs, git history, or a quick read-only probe), run that check right now instead of handing it back. Do not start the next fix until the premise is tested.
3. **Search established prior art and bring back how the industry solves it.** If the friction maps to a standard engineering, architecture, or product problem — or hides behind homegrown terminology — actively look up current industry practice and proven reference systems instead of guessing from memory or reinventing a bespoke abstraction. Name the accurate standard term(s), explain what carries over and where the analogy breaks, and pair the diagnosis with concrete options for how the industry fixes it and what fits this repo best. Do not dump a long glossary when one accurate term and one clear reference settle it.
4. **Stay honest about staying put.** Finding that the current direction is actually sound — and only needs a targeted local fix — is a completely valid outcome. Never manufacture a grand redesign to justify invoking this skill.

## Output shape

Keep it crisp and non-prescriptive (do not force rigid templates):

- What real outcome matters here.
- The key shared assumption or framing mismatch (if any), what read-only evidence already tested it, and how the direction changes if it does not hold.
- Standard industry framing and how proven systems solve it, paired with concrete fix options and your recommendation for this repo (when it is a general pattern, not a purely local quirk).
- Any remaining observation or cheap experiment needed before committing to a change.

## Rules

- **Read-only by default, never bare problems**: do not edit files, open issues, or start refactoring without confirmation, but always pair verified diagnosis with concrete recommended fixes.
- **No default refactoring bias**: proposing no rewrite — or proposing a tiny experiment before deciding — beats proposing a large refactor.
- **Dependency direction**: Layer 1 thinking skill; invokes no other skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
