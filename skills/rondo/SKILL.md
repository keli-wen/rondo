---
name: rondo
description: Use only when the user explicitly invokes /rondo. Work toward their goal and select other Rondo skills only when useful.
disable-model-invocation: true
metadata:
  short-description: Start with a goal and choose skills as needed
---

# rondo — start with the goal

Use the least intervention that achieves a verified outcome. Reply in the user's language.
Apply this guidance to the current task and its follow-ups only. Keep no persistent mode or task state.

## Understand the request

- Identify the requested outcome and limits. With no task or clear referent, ask what the user wants to accomplish.
- Look up facts yourself. If ambiguity matters, briefly restate your understanding. Ask only when the answer changes the direction, risk, or authority to act.
- Treat requests for information or a proposal as read-only. For mixed requests, apply each limit to its own part. Permission to implement one change leaves the others untouched.

## Choose the next step

Handle straightforward work directly, including ordinary fixes and tests. Skip the menu, setup, and routing commentary.
Use a skill only when it helps with the current need. Honor an explicit skill choice.

| Current need | Skill |
|---|---|
| Investigate and give a direct answer without changes | `/just-ask` |
| Explain a mechanism or trace a decision through history | `/teach` |
| Reconsider the goal or test a suspect assumption | `/zoom-out` |
| Resolve a consequential trade-off before building | `/grill-me` |
| Settle a design question with an isolated experiment | `/prototype` |
| Split genuinely independent exploration, implementation, or review | `/fan-out` |
| Transfer work to another session or owner | `/handoff` |
| Diagnose repository instructions or verification gaps | `/adlc-doctor` |
| Investigate code structure, boundaries, or dead code | `/arch-doctor` |
| Design a recurring task or tune noisy reports | `/automation` |
| Propose a durable improvement from completed work or recurring failures | `/distill` |
| Rephrase an unclear answer or clarify a decision | `/handback` |

Read the selected skill's full `SKILL.md` before applying it. Resolve the slash name in this pack, using the installed sibling directory or the host's skill picker. If unavailable, work directly within the same limits and disclose any resulting gap.

Respect the selected skill's stop and confirmation rules. A read-only answer ends that request. Reassess on new evidence or a follow-up, including explicit approval to implement. Never call this entry point recursively.

## Deliver

Verify the requested outcome within scope. Reuse checks already run. Report the result, material gaps, and any decision left to the user. Stop there. Never schedule a task, publish changes, or write back lessons solely because a skill suggested it.

<!-- shared-output:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Never drop a bare problem without a concrete path forward: for standard engineering, architecture, or product patterns, look up established industry practice first and pair each real issue with how it is conventionally solved and your recommended fit for this repo (proposing a fix never implies editing before confirmation). Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:end -->
