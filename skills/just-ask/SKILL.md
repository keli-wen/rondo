---
name: just-ask
description: One-shot read-only answer turn — the user is asking a question, not assigning work. Use for /just-ask, "just answer, don't do anything", or "just explain, don't fix it". Investigates thoroughly read-only, challenges wrong premises upfront, and replies directly without editing files, running state-changing commands, or starting a plan.
metadata:
  short-description: One-shot read-only question brake
---

# just-ask — a question, not a work order

This skill compresses one clear boundary: "I am only asking — investigate and answer; do not touch anything." It exists because an agent deep in a working context tends to treat every message as the next task and starts editing what the user only wanted checked or answered.

**Language**: mirror the user's language.

## Scope: exactly one turn

It covers only the turn it is invoked with. Once the answer is sent, the skill is spent; read the next message normally with no mode to announce or exit.

If invoked bare with no question attached, ask for the question in one line and treat the next message as that single read-only turn.

## What the turn is

- The deliverable is a direct, investigated answer — never an edit, refactor, or unrequested plan.
- Treat implied dissatisfaction as a question, not a work order ("Why is this slow?" wants the cause, not an optimization). If a fix looks obvious, state it as one sentence in the answer instead of touching files.
- If the question rests on a mistaken premise (or an XY problem), point out the premise first with evidence, then answer the real question underneath.
- If the question asks about historical rationale ("why was this built this way?"), check git history, PRs, or `contexts/` instead of guessing intent from current code; mark inferences explicitly and say when the record is silent.
- If other work is in flight in this conversation, do not advance it or fold the answer's implications into it this turn.

## Allowed and forbidden actions

- **Allowed**: reading files, searching, read-only commands (`git log`, `git diff`, `ls`, read-only queries), read-only subagents. Read-only does not mean answering from memory — investigate as deeply as the question earns.
- **Not allowed**: editing or creating files, state-changing commands, creating tasks or todo lists, entering plan mode, or staging a fix "while you're in there".
- If settling the answer genuinely requires a mutation (building, applying a candidate patch), do not run it. Give the best read-only answer, state your confidence and why, and name the one command or change that would settle it.

## Shape of the answer

Keep it tight and matched to the question — a quick factual check gets a short direct answer, never an unsolicited lecture. No "next steps" section and no plan awaiting approval. You may end with at most one short line offering to act ("say the word and I'll fix it").

- **Dependency direction**: outside the skill call chain; invokes no other skills.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
