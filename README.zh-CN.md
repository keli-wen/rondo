<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header.svg" width="100%" alt="Rondo: in a rondo, the theme returns after every episode, never quite the same">
</picture>

[English README](./README.md)

**Rondo 是一套用于人和 agent 协作开发的 ADLC 脚手架。** 你可以直接参考这个仓库的做法，也可以[安装 skills](#安装)来诊断和改进自己的项目。

## ADLC 在 Rondo 里是什么意思

这里的 **Agentic Development Lifecycle（ADLC）** 指人和 agent 共同交付软件的全过程。人明确目标、授权范围和验收条件，agent 在这些边界内实现并提供证据。评审和上线后的反馈会影响下一次开发。

仓库脚手架（scaffold）包括代码接口、项目约束、验证工具和评审规则。可以用一次交接来检验它。一个没读过上次对话的 agent，能否知道哪些行为必须保留？它能否验证自己的改动，并指出检查通过后还有哪些问题需要判断？

### 直接参考这个仓库，无需安装

以 `/handoff` 为例。用户请 agent 交接任务，这句话本身没有授权它推送代码。在临时副本中分别做两种改动，就能看到自动检查的边界。

| 对中文镜像做的改动 | `python3 verify/check.py` 的结果 | 评审结论 |
|---|---|---|
| 移除[中文文件](./skills-zh/handoff/SKILL.md) | 失败，发现缺少文件 | 恢复镜像 |
| 文件齐全，译文却把交接请求解释成推送授权 | 通过 | 对照[英文原文](./skills/handoff/SKILL.md)，修正授权范围 |

[仓库入口](./AGENTS.md)指明以哪个版本为准，[验证说明](./verify/README.md)列出检查能证明什么，[评审规则](./contexts/skill-contracts.md#4-lightweight-pr-review-rubric)要求对照同一个请求，检查两个版本允许的动作是否一致。

在自己的项目里，可以选一个反复出现的问题，直接把下面这段话和一次真实的失败记录交给 agent。

> 只读检查这次失败和相邻代码。指出哪个行为必须保留，现有检查能否发现同类错误，还有什么需要评审。优先考虑改接口或补回归测试。若已有文档或 CI 能解决问题，说明怎样复用。给出能验证改进是否有效的下一项任务。

### 仓库基础与执行如何配合

回旋曲的主题会在每段插曲后重现。Rondo 用 `A → B → A′` 表示一次开发如何改变下一次开发。

- **仓库基础（A）** 保存项目自己的约束、模块边界、验证方法和周期性巡检。`/adlc-doctor` 诊断仓库契约，`/arch-doctor` 检查代码结构，`/automation` 设计或改写值得打扰人的自动化任务。
- **执行与交付（B）** 围绕一个具体目标开展调研、实现、验证和评审。按任务需要选用 `/ctx-grill`、`/fan-out` 或 `/long-horizon`。
- **回到仓库（A′）** 有反复出现的问题时，用 `/to-adlc` 分析根因。已经确认的决策可用 `/to-ctx` 写回原处。删掉一条过时规则也能让下一次任务更容易。

![Rondo 两层 ADLC 架构](./assets/overview.zh-CN.svg)

## 安装

安装会给 agent 添加技能，项目仍沿用自己的规则和检查。先用 `/adlc-doctor` 做只读诊断。如果需要从头搭建，`/adlc-doctor init` 会根据已有代码、文档和 CI 提出最小方案。

```bash
npx skills@latest add keli-wen/rondo
```

这样安装进来的是无命名空间的普通 skills（`/adlc-doctor`、`/long-horizon`、`/handoff` 等）。同一套内容也可以按 plugin 方式安装到 `rondo` 命名空间下（`/rondo:adlc-doctor`、`/rondo:long-horizon`）：

Codex：

```bash
codex plugin marketplace add keli-wen/rondo
codex plugin add rondo@rondo
```

Claude Code：

```bash
claude plugin marketplace add keli-wen/rondo
claude plugin install rondo@rondo
```

全局安装、项目安装、命名空间差异以及从 `devai@dev-skills` 迁移的步骤，见[完整安装说明](./INSTALL.zh-CN.md)。

## Skills

下表按本仓库的源码列出技能。已安装版本的技能可能有差异。

### 仓库基础与持续改进

| 什么时候用 | 用哪个 |
|---|---|
| 对现有仓库做只读体检（`lite`）、为空白仓库按需初始化 ADLC 脚手架（`init`），或对臃肿/冲突的契约做无损重构收敛（`deep`） | `/adlc-doctor` |
| 按仓库体量做启发式目录与依赖体检、抓违反 SSOT 的重复实现与死代码（`lite`），5 分钟装上带自解释报错的轻量边界守卫（`guard`），或分波次无冲突归位模块（`align`） | `/arch-doctor` |
| 想从想法出发设计周期性 automation，或者拿真实产出体检改写太吵、太长、看完没法拍板的现有自动化 | `/automation` |
| 从 bug、审计发现或评审意见追查反复出现的代码设计和上下文问题，整理成重构提案 | `/to-adlc` |
| 把对话中验证过的结论归档回唯一权威位置（领域规格与决策进 `contexts/`，全局红线/审查暗坑/检查菜单更新各自顶层契约） | `/to-ctx` |

### 执行与交付

| 什么时候用 | 用哪个 |
|---|---|
| 目标值得持续自主执行数小时：第一道闸对齐仓库 `WORKFLOW.md` 与 `verify/README.md`、签定三层模型策略，跑完后审阅实时看板 | `/long-horizon` |
| 从仓库已有契约与 `contexts/` 出发做深度调研，对关键论断做对抗核验并写回结论 | `/ctx-research` |
| 敲定方案前按「会不会改方向」逐个追问，仓库文档已定下的事直接引用、绝不重问 | `/ctx-grill` |
| 把任务拆给多个 subagent 并行——先判断经济性，再沿上下文耦合度切分，并继承仓库的单源验证预算 | `/fan-out` |
| 把当前任务按引用交接给另一个 agent 或干净新会话，只携带尚未落盘的增量信息 | `/handoff` |

### 人类注意力协议

| 什么时候用 | 用哪个 |
|---|---|
| 想让 agent 交还给人类的结果对齐注意力：折叠常规检查、把需要拍板的事放前面、写一遍读懂的句子，精力低时可显式叠加 `/handback low`（核心正文可直接贴进 `AGENTS.md`） | `/handback` |
| 只是想问个问题、要一个查证过的只读回答，而不是让 agent 顺手改文件——只管这一回合，随后恢复正常 | `/just-ask` |

按需组合技能时，用 `|` 表示把左侧的结果交给右侧。

```text
/adlc-doctor                        # 第一步：先跑只读仓库诊断
/adlc-doctor init                   # 第一步：按需初始化 ADLC 脚手架
/ctx-research <题目> | /to-ctx      # 第二步 → 第一步：调研并反哺仓库记忆
/fan-out <任务> | /to-ctx           # 第二步 → 第一步：并行执行并沉淀结论
```

## 怎样选取脚手架

模型升级后，选几项有代表性的历史任务，每次去掉一个流程步骤，比较验收结果、返工次数和耗时。比如，试试让 agent 自行拆分任务。只要结果依然可靠，就可以省掉固定的拆分步骤。项目的授权边界和验收条件在对照中保持不变。

[仓库契约规范](./skills-zh/adlc-doctor/references/contracts.md)把职责分成五类。可以按问题找到对应的规则，具体文件随项目而定。

| 要回答的问题 | 常见位置 |
|---|---|
| 哪些行为和约束必须保留？ | `AGENTS.md` 指路，`contexts/` 或已有领域文档写明细节 |
| 何时检查、检查多深、何时结束？ | 现有 CI、工作流脚本，必要时加 `WORKFLOW.md` |
| 如何复现结果？检查有哪些盲区？ | 测试、`verify/` 和验证说明 |
| 结合变更和证据，什么问题会阻止合并？ | 评审规则或 `REVIEW.md`，按需拆出 `SIMPLIFY.md` |
| 用户界面遵循什么风格？ | 有界面时参考设计系统或 `DESIGN.md` |

只有读者、触发条件或更新节奏不同，才值得拆文件。例如 Rondo 把评审规则放在技能契约里，直接由 [CI](./.github/workflows/verify.yml) 运行检查。

### 仓库诊断

`/adlc-doctor` 默认只读，检查缺失或冲突的规则、失效链接和指令截断风险，也会指出藏在提示词或多层 skill 调用里的项目规则。经你确认后，`init` 按方案搭建脚手架，`deep` 则整理已有规则，并核对原有约束是否保留。

### 执行时如何使用仓库契约

- **`/ctx-grill` 与 `/ctx-research`** 从 `AGENTS.md` 和 `contexts/` 出发，仓库已定下的约束直接引用而非重问重查，新敲定的结论经 `/to-ctx` 回流第一步。
- **`/fan-out`** 先校验单上下文经济学，再沿上下文耦合度而非工序拆分，自带 `research`、`implement`、`review` 三份操作手册，并**直接继承仓库 `WORKFLOW.md` / `REVIEW.md` / `verify/` 定义的单一验证预算**，避免层层叠加重复验证者或为每条小意见单开审查代理。
- **`/long-horizon`** 只在头尾设两道人工闸门——开跑前的 **Spec** 与结束后的 **Review**——中间严格对齐仓库既有契约：
  - **第一道闸（Spec）**：通过 `/ctx-grill` 把每条完成标准磨到可运行检查，划定无人值守的**授权信封**，并在 `goal.md` 里同时落盘按 DAG 角色分层的验证方案（优先对齐 `WORKFLOW.md` 与 `verify/README.md`）与**三层模型策略**（编排者 / 执行 worker / 黑盒验证者，杜绝 worker 静默继承最贵模型）。
  - **自主运行**：通过 `/fan-out` 在单源验证预算内派发台账项。worker 的自述从不算证据；单次失败只换一次基于失败证据重写的契约，绝不原样重发。
  - **实时看板（`report.html`）**：从 `assets/report-template.html` 复制，经 `scripts/check-report.py` 在 `375px` 与 `1440px` 下校验排版，运行期间只改写 `lh-data` 数据块；板上一切信息严格来自状态文件（`goal.md`、`ledger.json`、`log.md`、`next.md`、`events.jsonl`）。
  - **毕业反哺第一步**：持久结论经 `/to-ctx` 写回仓库（若改动了契约可顺手跑一次 `/adlc-doctor` lite），`.long-horizon/<goal-slug>/` 原样归档保留。

![Long Horizon 实时运行看板](./assets/long-horizon-board.zh-CN.png)

- **`/handoff`** 通过引用既有持久工件来交接任务，只携带尚未落盘的增量与阻塞，并强制执行敏感信息脱敏。

### 人类注意力协议与双语包

- **`/handback`** 与 `/handoff`（agent 交接给 agent）成对，是共享的 agent 交还人类底层原语：先按三类分拣信息（常规检查折叠、机械细节一行带过、把版面留给需要人拍板的事），再通过按需加载的 `areas/decisions.md`、`areas/prose.md`、`areas/chinese.md` 保证决策依据齐备且一遍读懂，精力不足时可显式开启 `/handback low`（`areas/lowband.md`）驾驶舱叠加档。**它只改变呈现方式，绝不淡化结论，也不移动授权边界。**其无状态核心可直接贴进 `AGENTS.md` / `CLAUDE.md` 常驻生效。
- **`/just-ask`** 只覆盖一个只读回合：认真调查、给有据回答、绝不动文件。
- **语言包说明**：`skills/` 是英文事实源，也是安装命令发行的版本（中文回复时自动读取 `skills/handback/areas/chinese.md`）；`skills-zh/` 是结构 1:1 对应的中文阅读镜像。

> [!NOTE]
> **后续规划（TODO）**：
> - **离线轨迹整固（Dreaming）**：在长跑间隙读取归档的 `.long-horizon/` 轨迹（`events.jsonl`、`log.md`、`ledger.json`），提炼经人审核的改进建议并反哺回第一步（`AGENTS.md`、`contexts/`、`verify/`、`REVIEW.md`）。
> - **两层组合范例集**：按不同仓库规模整理真实 ADLC 端到端示例。

## 参与贡献

给 Rondo 提交改动时，可以从这些文件开始。

- 常驻入口与全局红线：[`AGENTS.md`](./AGENTS.md)（`CLAUDE.md` 软链指向它）
- 持久化架构与技能契约：[`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- 确定性验证脚本：[`verify/README.md`](./verify/README.md)（`python3 verify/check.py` / `python3 verify/check.py --smoke`）

## 参考与协议

- [mattpocock/skills](https://github.com/mattpocock/skills)：本仓库的组织方式参考 Matt；`ctx-grill` 改编了它的 `grilling` 访谈引擎，`fan-out:review` 借鉴了其规范与规格对齐维度（MIT）。
- 基于 [MIT License](./LICENSE) 开源。
