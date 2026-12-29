# adlc-doctor：init（按需初始化 ADLC 脚手架）

当仓库几乎还没有 ADLC 结构、用户希望把它改造成 Agent-Native 仓库时，连同 `references/contracts.md` 一起读取本篇。只生成当前仓库真实复杂度配得上的显式脚手架，绝不灌空壳样板或隐性 prompt hack。

## 1. 先只读摸排仓库

在提议任何文件前，先摸清仓库真实面貌：

1. **形态与技术栈**：语言、包管理器、单包还是 monorepo、库/CLI 还是前端/移动端 UI 或后端服务。
2. **既有事实源**：`README*`、`CONTRIBUTING*`、CI 工作流（`.github/workflows/*`）、linter/formatter、现有测试命令、`docs/` 或 ADR，以及零散的 `AGENTS.md` / `CLAUDE.md` / `GEMINI.md`。
3. **真实风险面**：持久化 schema 或数据迁移、鉴权/隐私边界、外部付费 API、发布流水线，或跨端兼容契约。

不要凭空编造仓库不存在的规矩。脚手架里的每一条红线与命令都必须能追溯到实际文件、脚本或用户的明确决定。

## 2. 按仓库成熟度选择最小脚手架

严格遵循 `references/contracts.md` §1——切分职能，绝不为凑齐文件名而建空壳：

| 仓库成熟度 | 推荐起步脚手架 | 暂缓，待触发条件出现再加 |
|---|---|---|
| **小型库 / CLI / 文档 / Skill 包** | `AGENTS.md`（若团队用 Claude Code 可配 `CLAUDE.md -> AGENTS.md` 软链）、`contexts/CONTEXT_MAP.md`、登记真实可运行命令的 `verify/README.md` | `WORKFLOW.md`、`REVIEW.md`、`SIMPLIFY.md`、`DESIGN.md` |
| **活跃应用 / 服务 / 多模块仓库** | 以上三项，外加 `WORKFLOW.md`（快慢分层门禁 + `1 + 1` 收敛）与 `< 60` 行、贴合本仓真实故障模式的 `REVIEW.md` | `SIMPLIFY.md`（2–3 条减法规则留在 `REVIEW.md` 即可）、`DESIGN.md`（无用户界面不建） |
| **多人协作 / 高风险含 UI 产品** | 五项职能按需清晰拆分，含面向界面的 `DESIGN.md` 与 `verify/README.md` 中的隔离 `smoke` 入口 | 没有独立读者或触发时机的额外文档 |

动手写文件前，先把这份具体清单（每个文件管什么、哪些刻意省略及原因）交给用户确认。

## 3. 写入清晰、无 hack 的脚手架

- **`AGENTS.md`**（初始控制在 `< 100 行` 且 `< 6 KB`）：四块紧凑结构——（1）2–3 行项目定位 + 一句话渐进式披露说明；（2）按工作起点分组的场景路由；（3）5–7 条高后果真实红线（不写通用编码废话，不抄 linter 规则）；（4）目录速览、已核实的命令与已知环境陷阱。
- **`contexts/CONTEXT_MAP.md`**：文档放置规则（供 `/distill` 使用）、命名与日期约定，以及既有持久文档登记表（直接链接既有 `docs/` 或 ADR，不必强行搬家）。
- **`verify/README.md`**：只登记今天真能跑起来的命令（快速内循环 vs. 出口 `gate` / `smoke`）、大致耗时、各自能证明什么以及**明确写出的覆盖盲区**——绝不写散文 `VERIFY.md`，绝不虚构尚未实现的命令。
- **`WORKFLOW.md` 与 `REVIEW.md`** *（仅当第 2 步确认需要时）*：严守 `references/contracts.md` 边界——分层路由与轮次放 `WORKFLOW.md`；本仓校准的 `BLOCKER` 底线、禁标静音单与 Diff 变更态检查放 `REVIEW.md`。

## 4. 交付前核验

结束前逐项核对：
1. 对 `AGENTS.md` 跑 `wc -l -c`，确认远低于 `< 120 行` 与 `< 8 KB` 预算。
2. 核实 `AGENTS.md` 与 `verify/README.md` 中出现的每个相对路径和命令都真实存在（安全的前提下直接跑一遍快检）。
3. 汇报新建的文件、刻意省略的部分（以及将来何时补加）和待用户补充的缺口（如团队专属发布门禁）。不自动 commit 或 push。
