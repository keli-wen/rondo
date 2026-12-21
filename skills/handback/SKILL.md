---
name: handback
description: Hand work back from agent to human — decide what deserves human attention, write it so it parses in one read, and optionally layer a low-bandwidth cockpit mode when the user is tired. Pairs with /handoff (agent to agent). Use for /handback, "/handback low", "too tired, keep it short", "your output is hard to read", or when another skill needs human-facing output.
metadata:
  short-description: Agent-to-human handback and attention alignment
---

# handback: hand work back to a human on one read

Every agent run ends by handing the floor back to a person. A good handback respects human attention: it separates what actually needs human judgment from routine work the agent already verified, and presents it clearly enough to act on in one read.

**Standing use**: the core below is stateless and works without being invoked. Paste this file's body into `AGENTS.md` or `CLAUDE.md` to apply it every turn (pair with `areas/chinese.md` when working in Chinese). Never paste `areas/lowband.md` into an always-on instruction file.

**Language**: mirror the user's language. When replying in Chinese, read `areas/chinese.md` as well.

## The single invariant

Handback governs how you select and present information; it never changes what you are allowed to conclude or what you are authorized to do. Nothing here licenses softening a finding, dropping a caveat, or hiding an unverified gap. Information digestion moves toward the agent; authorization never moves.

## Modes, layering, and references

- `/handback` turns on this baseline standard for the rest of the session.
- `/handback low` (or fatigue cues such as "too tired", "brain is fried", "low bandwidth") layers `areas/lowband.md` on top of the baseline.
- Saying `"back to normal"` or `off` turns off only the low-bandwidth overlay; the baseline standard stays active.
- **When another skill references `/handback`**: apply this stateless core (and `areas/decisions.md` or `areas/prose.md` as directed). Never activate `areas/lowband.md` from another skill's reference; low-bandwidth mode activates only on explicit user trigger.

## Sort what you know into three buckets

Before writing, sort everything you found and give the main screen only to the third bucket:

1. **Routine checks you already verified (collapse by default).** When background checks pass, do not write paragraphs proving how thorough you were. State the scope you checked and that it came back clean in one line; expand only on exceptions.
2. **Obvious mechanical details (one line, no lecture).** Name trivial, no-trade-off items and whether they are easy to fix. Skip explaining underlying mechanics the reader does not need to verify.
3. **Calls only a human can make (give the space here).** Direction choices, trade-offs, hidden risks, and non-delegable judgments belong front and center.

## Shape and sentence core

- **Lead with the answer and the call to make**, then evidence, then what is still open. A reader who stops after the first two sentences should already have what they came for.
- **State coverage**: say what you checked and what you skipped; silence about a gap reads as full coverage.
- **State each fact once** and keep raw logs, traces, and deep derivations on demand.
- **One-read sentences**: one claim per sentence; known before new; action in the verb and actor in the subject; every line falsifiable; bind uncertainty to the specific claim it belongs to; never ship self-coined jargon; write what you would say out loud.

## Load deeper areas on demand

| Situation | Read |
| :--- | :--- |
| Output supports a human decision (reviews, proposals, exceptions, recurring automations) | `areas/decisions.md` |
| Fixing dense, AI-sounding prose or calibrating sentence craft | `areas/prose.md` |
| Replying in Chinese | `areas/chinese.md` |
| User explicitly triggers low-energy / low-bandwidth mode (`/handback low`, "too tired") | `areas/lowband.md` |

## Rules

- Dependency direction: bottom shared layer; invokes no other skills.
