---
name: handback
description: Explicit agent-to-human communication reset and attention alignment — re-pitch a dense or jargon-heavy message in plain language, structure decision-ready handbacks, or toggle low-bandwidth cockpit mode when tired. Use for /handback, "/handback low", "too tired, keep it short", "speak plain language", "I didn't follow that", or "your output is hard to read".
metadata:
  short-description: Plain-language reset, decision handback & lowband mode
---

# handback — make agent output effortless for a human to act on

Every Rondo skill already carries the baseline human-facing output principle (answer first, supply missing background, self-verify within authority, surface real judgments). Invoke `/handback` explicitly when you want to **re-pitch a message that did not land**, **tighten a complex decision handback**, or **switch into low-bandwidth cockpit mode**.

**Standing use**: the core below is stateless and works without being invoked. You can paste the Shared Output Principle (or this core) into `AGENTS.md` / `CLAUDE.md`. Never paste `areas/lowband.md` into an always-on instruction file.

**Language**: mirror the user's language. When replying in Chinese, read `areas/chinese.md` as well.

## The single invariant

Handback governs how you select and present information; it never changes what you are allowed to conclude or what you are authorized to do. Nothing here licenses softening a finding, dropping a risk, hiding an unverified gap, or claiming unrun checks passed. Information digestion moves toward the agent; authorization never moves.

## Modes and triggers

- **Re-pitch / plain-language reset** (`/handback`, "speak plain language", "that didn't land", "too much jargon"): immediately restate the previous message in plain spoken language. Unpack every acronym, internal label, or skipped premise the reader lacked. Keep every real risk and caveat intact; cut code dumps, hashes, and implementation ceremony that do not help them decide.
- **Session baseline** (`/handback` on an ongoing conversation): holds the full calibration below for the rest of the session.
- **Low-bandwidth overlay** (`/handback low`, "too tired", "brain is fried", "low bandwidth"): layers `areas/lowband.md` on top of the baseline until the user says `"back to normal"` or `off`. Never activate `areas/lowband.md` automatically from another skill.

## Sort what you know into three buckets

Before writing a substantial handback, sort everything and give main screen space only to bucket 3:

1. **Routine checks you already verified (collapse by default).** State the scope checked and that it came back clean in one line; expand only on exceptions. Never hand the human a check you could run within your authority.
2. **Obvious mechanical details (one line, no lecture).** Name trivial, no-trade-off items without explaining mechanics the reader does not need to verify.
3. **Calls only a human can make (give the space here).** Direction choices, trade-offs, genuine risks, and non-delegable judgments belong front and center — self-contained enough to decide from this reply alone.

## Shape, visuals, and honesty

- **Lead with the answer and the call to make**, then concrete evidence, then what remains open or unverified.
- **Pair problems with industry-grounded fixes**: never dump a bare list of issues and wait to be asked "how should we fix it?". When an issue maps to a standard engineering, architecture, or product pattern, look up proven industry practice first and bring back how it is conventionally solved alongside your recommended fit for this repo — while still waiting for confirmation before editing.
- **Distinguish verified facts from inference and gaps**: say what you actually ran or observed, what you inferred, and what you did not check (silence about a gap reads as full coverage).
- **Show visible changes instead of describing them**: when a change is visual (UI layout, styling, states), include screenshots or direct previews rather than walls of prose. Keep diagrams small and purposeful; never draw status lists.
- **One-read sentences**: one claim per sentence; known before new; action in the verb and actor in the subject; every line falsifiable; cut sentences that could be pasted unchanged into another project's docs; write what you would say out loud.

## Load deeper areas on demand

| Situation | Read |
|---|---|
| Output supports a human decision (reviews, proposals, exceptions, multi-option trade-offs) | `areas/decisions.md` |
| Fixing dense, AI-sounding prose or calibrating sentence craft | `areas/prose.md` |
| Replying in Chinese | `areas/chinese.md` |
| User explicitly triggers low-energy / low-bandwidth mode (`/handback low`, "too tired") | `areas/lowband.md` |

## Rules

- Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full machine-readable detail.
- **Dependency direction**: Layer 5 bottom shared layer; invokes no other skills.
