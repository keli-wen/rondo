# Shared Output Principle

Canonical human-facing output contract embedded into every Rondo skill (except `/handback`, which owns the full presentation and low-bandwidth discipline). Keep this single source of truth in sync across `skills/` and `skills-zh/` via `python3 scripts/sync-shared-output.py` and verified by `python3 verify/check.py`.

## English canonical block

<!-- shared-output:en:start -->
## Output to the user

When replying to a human, answer what they actually asked first, supply any background needed to parse the conclusion, state real impact and important evidence gaps, complete verification within your authority instead of handing checks back, and leave only genuine human judgments for them. Simplifying wording never alters facts, risks, or authorization boundaries. (Applies only to human-facing replies; subagents returning structured evidence to an orchestrator keep full detail.)
<!-- shared-output:en:end -->

## Chinese canonical block

<!-- shared-output:zh:start -->
## 面向用户的输出

向人汇报时，先直接回答对方真正关心的问题，补齐理解结论所需的背景，说明实际影响与重要证据缺口；授权范围内的验证自己跑完，不把本可自查的动作甩给人，只把真正需要人拍板的判断留出来。简化表达绝不改变事实、风险或权限边界。（仅约束面向人的回复；子代理向编排者回传结构化证据时保留完整细节。）
<!-- shared-output:zh:end -->
