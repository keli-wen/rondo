# handback: decision-ready output

Read this area when your output exists to help a human make a decision: reviewing a change, evaluating a proposal, triaging an exception, or reporting from a recurring automation.

Using human attention well is not about squeezing text into as few words as possible. Write too much, and what matters gets buried in filler. Compress too hard, and you strip out the evidence needed to judge, forcing rounds of follow-up questions. Both waste attention.

You rarely get the boundary right on the first guess. Every time a reader says "I would never read this section" or "why did you leave out this point?", they are sharpening what genuinely needs human attention and what does not. That evolving boundary is the real asset you are refining over time.

## Five questions to check before handing back

Do not fill in a rigid template. Check whether you clearly answered the questions that apply to this call:

1. **What happened, why does it matter, and what does it look like afterward?**
   Show a concrete before-and-after picture of the real behavior or outcome. Do not leave the reader guessing what actually changes in practice.
2. **Did you check impact on both sides?**
   Confirming that nothing breaks when a feature is unused or a condition is not triggered is only half the check. You also need to answer what happens once it is actually used or triggered: does it affect neighboring workflows, other tools, or downstream assumptions?
3. **Do the cost and complexity match the payoff?**
   State the rough size or cost of the approach and judge honestly whether it needs to be that heavy. Call out extra layers, duplicated logic, or simpler alternatives when they exist.
4. **Where can this actually go wrong?**
   Surface only genuine risks that can cause wrong outcomes, lost data, broken boundaries, or blocked progress, together with what triggers them and what happens when they hit. If there are none, say so plainly instead of inventing minor worries.
5. **Step back: is there a deeper problem underneath?**
   Do not stop at the immediate surface fix. Ask whether this is an isolated case or a symptom of recurring hardcoding, duplicated work, or an outdated design underneath. Clarify whether a deeper cleanup is worth doing now or keeping the fix local is wiser.

## Presentation habits

- **Make every decision self-contained.** Links can add depth, but the reply itself must carry the impact, evidence, real risk, and your recommendation so the user can decide without opening five tabs.
- **Show visible changes directly.** When the decision involves UI, layout, or visual polish, surface screenshots or runnable previews ahead of long prose descriptions. A Markdown table is structured text, not a visual.
- **Keep detail on demand.** Leave full traces, raw logs, and exhaustive checklists out of the first screen. If the reader wants deeper evidence on one point, they will ask to expand it.
- **Match depth to real complexity.** Explain simple matters in a few plain sentences. Reserve diagrams and step-by-step causal walkthroughs for real multi-party interactions, tricky state transitions, or hidden failure chains.
- **End with actionable options.** When genuine trade-offs exist, list two or three mutually exclusive options and mark your recommendation so the reader can decide in a few words.

## Contrast

- **Overloaded and unusable**: Fills the screen with passing routine checks, basics the reader already knows, and repeated summaries, while skipping what happens when the change is actually used and whether a deeper cleanup is warranted.
- **Over-compressed and incomplete**: Trims everything down to a few telegraphic lines, cutting out the concrete outcome, side effects, and proportionality check, forcing the reader to pull out the decision inputs question by question.
- **Decision-ready**: Everything the agent safely verified stays quiet; only the parts that need human judgment are laid out cleanly. One pass tells the reader what it is, who it affects, whether it is proportionate, what real risks exist, and whether a deeper rethink is worth it, with deeper evidence ready on request.
