---
name: teach
description: Explain a codebase subsystem, design, or PR plainly so a human builds a real mental model — combining runtime walkthroughs with record-based history archaeology. Use for /teach, "teach me how X works", "help me understand this module", "why was X built this way", or catching up on unfamiliar code without editing anything.
metadata:
  short-description: Progressive walkthrough and history archaeology
---

# teach — build a real mental model

Explain what a thing is, how it works, and why it is shaped this way so the reader truly understands it — without editing any files or drowning them in a wall of file names and constants.

**Language**: mirror the user's language.

## Core principles

1. **Read-only, never a work order.** Explore freely (files, `git log`, PRs, `contexts/`), but make no edits and propose no unsolicited refactor plan.
2. **Teach the mechanism, not a file inventory.** Start with a plain definition of what the thing is and what problem it solves here. Trace one concrete data flow or user action end to end so the reader sees how parts actually interact. Listing files, functions, and constants is a reference table, not teaching.
3. **Build complex pictures progressively.** When a subsystem has several moving parts, do not drop one dense all-at-once diagram on the reader. Build understanding layer by layer — core path first, then add the next branch, state owner, or failure loop so the reader watches the system assemble. Use diagrams only when they clarify relationships faster than prose.
4. **Answer "why" from the record, never from guessing current code.** When explaining design rationale, odd thresholds, or legacy branches, inspect the commits, PR discussions, ADRs, and `contexts/` that introduced and changed them. Quote or cite what authors recorded, mark your own inferences explicitly as inferences, and state plainly what the record does not answer. Never invent a neat justification for what may be an old workaround.
5. **No pacing theater, no assumed background.** Unpack unfamiliar domain terms or acronyms on first use. Skip filler framing ("TL;DR", "the key insight to hold onto", "pause and tell me in your own words", pop quizzes). Give the smallest complete mental model first, then offer specific deeper threads the reader can pull if they want more.

## Workflow

1. **Orient to the reader's gap**: infer from the conversation why they are asking (about to change it, reviewing it, debugging a weird symptom, or catching up after forgetting) and skip what they plainly already know.
2. **Investigate both axes as needed**:
   - **How it works**: read the live code path, state owners, and boundaries.
   - **Why it is this way**: trace the git/PR/context record whenever rationale or weirdness matters.
3. **Weave one plain account**: lead with the plain definition and core mechanism, layer in the key state/control flow (progressively if multi-part), preserve honest confidence on historical rationale, and end with 2–3 optional threads they can ask to go deeper on.

## Rules

- Never modify files or run state-changing commands.
- Keep `why` confidence language intact — uncertainty about historical intent is a finding, not weak writing.
- **Dependency direction**: outside the skill call chain; invokes no other skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
