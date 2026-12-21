---
name: adlc-doctor
description: 诊断、初始化并无损重构仓库的 Agentic 开发生命周期（ADLC）根基配置——涵盖常驻指令（AGENTS.md、CLAUDE.md、GEMINI.md）及同级契约（contexts/、WORKFLOW.md、verify/、REVIEW.md）。适用于 /adlc-doctor、「给仓库做 ADLC 体检」「把仓库改造成 Agent-Native」「初始化 ADLC 脚手架」「瘦身 AGENTS.md」「体检 CLAUDE.md」，或常驻规则膨胀、过时、互相冲突时。分两步工作：先只读诊断（lite），再按需初始化脚手架（init）或无损重构（deep）。
metadata:
  short-description: 诊断、初始化并收敛 ADLC 仓库根基
---

# adlc-doctor

建设并维护让 agent 执行层真正发挥作用的**仓库治理与契约 Setup 根基**。执行层技能（`/ctx-grill`、`/fan-out`、`/long-horizon`）只有在整理好的 Agent-Native 仓库上才能跑出效果——而更好的仓库配置，正是跨轮次自我进化与 ADLC 真正落地的载体。指令与顶层契约治理归本 skill；若需诊断或收口 `src/` 内部的模块目录拓扑、依赖方向、SSOT 重复实现与死代码，提示用户配合使用 `/arch-doctor`。

常驻入口文件（`AGENTS.md`、`CLAUDE.md`、`GEMINI.md` 及 always-on 规则）里的每一行都在每轮对话里占上下文预算；一旦越过宿主 harness 的注入上限，末尾内容会被静默截断（最常被切掉的恰恰是环境陷阱和运行时 gotchas）。入口只保留**几乎每轮都用得到的内容**，其余业务规格、工作流路由、验证菜单与评审标尺各自归回唯一权威位置，按场景渐进式披露。

**语言**：对话回复跟随用户；修改仓库文件遵循仓库既有的文档语言。

## 两步工作流：先诊断，再改造

动手前先读对应 reference，不要做完再补看：

- **第一步 — 只读诊断（`lite`，`references/lite.md`）**：运行 `/adlc-doctor`、快速健康诊断或 PR 前巡检时的默认模式。纯只读体检：评估体积与截断风险，标出常驻膨胀内容、隐性 prompt hack 或项目私有万能中转 skill、死链、过期或跨契约冲突指令（对照 `references/contracts.md` 排查同级 ADLC 文件打架与审查乒乓陷阱）以及耦合大表。若仓库尚无基础配置，则诊断 ADLC 准备度缺口并建议进入 **Init**。除非用户明确要求，否则不改文件。
- **第二步 A — 初始化脚手架（`init`，`references/scaffold.md` + `references/contracts.md`）**：当仓库几乎还没有 ADLC 结构时（`/adlc-doctor init`、「初始化 ADLC」「把仓库改造成 Agent-Native」）。先摸清仓库现状，再仅按项目复杂度与风险面提议恰如其分的最小脚手架，经用户确认后落盘并核验链接与体积预算。
- **第二步 B — 无损重构（`deep`，`references/deep.md` + `references/contracts.md`）**：当仓库已有臃肿或互相打架的规则时（`/adlc-doctor deep`、「瘦身 CLAUDE.md」「做渐进式披露」或在 lite 诊断后说「改吧」）。多代理无损重构：并行扇出只读审计（入口路由、ADLC 顶层契约与可执行流一致性、`verify/` 验证基建），按仓库既有放置规则（对齐 `/to-ctx`）把细则迁入 `contexts/`，最后由独立干净上下文核验零规则遗失与全链路可达。

用户未指定模式时，始终先跑 **第一步（`lite`）**，再给出具体的 **Init** 或 **Deep** 改造方案供确认。

## 规则

- **显式脚手架与诊断，绝不做隐性 hack**：每份契约都应是可读、可审计、进版本控制的纯文本文件，且归属唯一。主动标出并清理隐性 prompt 魔术、与 linter 重复的无效说教，以及项目私有的 `<repo>-dev` 万能包装 skill。
- **默认无损**：严禁静默删掉仍在生效的约束、例外或踩坑记录；应将其迁至唯一正文归属地（`contexts/`、`docs/`、顶层 ADLC 契约或跨项目复用的能力型 skill），并在入口保留一行场景指针。只有确认已失效、被替代或无人执行的规则才可删除，且必须在报告中逐条列明。
- **一个事实一个归属**：新建文档或契约前先查是否已有归属正文，能合并更新或链接就不另建第二份真值。
- **尊重符号链接**：遇 `AGENTS.md -> CLAUDE.md`（或反向）时只审计一次、编辑真实目标文件，不破坏软链。
- **按真实入口分组路由**：把场景指针拆成清晰的主题组（业务模块、开发与审查规范、排查与运维、外部协作与文档），不要堆成一张耦合的平铺大表。
- **留判断力，砍微观说教与脆弱脚本**：标出过度指挥模型思考、与仓库实际做法冲突、与 linter / schema 重复，或试图用脆弱正则路由脚本、手工测试文件登记表、死板文件名/行数正则卡点去替代清晰指令与 In-Context Learning 的设计。
- **不擅自提交推送**：不执行 `git commit` / `git push`，版本控制留给用户的工作流。
- **依赖方向**：可在 deep 模式并行审计时使用 `/fan-out`，并遵循 `/to-ctx` 的放置规则；绝不调用面向用户的 skill。
