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

回旋曲的主题会在每段插曲后重现。Rondo 用 `A → B → A′` 表示一次开发（`B`）如何改进它起步时的仓库（`A`），同时在每次交还结果时守住人类的注意力。

- **仓库基础（`A`）** 保存项目自己的约束、模块边界、验证方法和周期性巡检。`/adlc-doctor` 诊断仓库契约，`/arch-doctor` 检查代码结构，`/automation` 设计或改写值得打扰人的自动化任务。
- **执行与交付（`B`）** 围绕一个具体目标开展方案拷问、并行派发和跨会话交接。按任务需要选用 `/ctx-grill`、`/fan-out` 或 `/handoff`。
- **回到仓库（`A′`）** 有反复出现的问题时，用 `/to-adlc` 把表面症状追查到代码设计与上下文缺口（已确认的结论也可用 `/to-ctx` 写回原处）。删掉一条过时规则也能让下一次任务更容易。
- **交还给人（贯穿整条闭环）** 通过 `/handback`（与 `/handoff` 成对）把常规通过项收起来、只把需要人判断的信息端到面前，并用 `/just-ask` 处理纯只读提问回合。

```mermaid
flowchart LR
  A["仓库基础 (A)<br/>/adlc-doctor · /arch-doctor · /automation"]
  B["执行交付 (B)<br/>/ctx-grill · /fan-out · /handoff"]
  AP["回流沉淀 (A′)<br/>/to-adlc · /to-ctx"]
  H["人类决策<br/>/handback · /just-ask"]

  A --> B
  B --> AP
  AP --> A
  A -.-> H
  B -.-> H
  AP -.-> H
```

## 安装

安装会给 agent 添加技能，项目仍沿用自己的规则和检查。先用 `/adlc-doctor` 做只读诊断。如果需要从头搭建，`/adlc-doctor init` 会根据已有代码、文档和 CI 提出最小方案。

```bash
npx skills@latest add keli-wen/rondo
```

这样安装进来的是无命名空间的普通 skills（`/adlc-doctor`、`/arch-doctor`、`/to-adlc`、`/handoff`、`/handback`、`/automation` 等）。同一套内容也可以按 plugin 方式安装到 `rondo` 命名空间下（`/rondo:adlc-doctor`、`/rondo:handback`）：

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
| 把任务拆给多个 subagent 并行：先判断经济性，再沿上下文耦合度切分，并继承仓库的单源验证预算 | `/fan-out` |
| 敲定方案前按“会不会改方向”逐个追问，仓库文档已定下的事直接引用、绝不重问 | `/ctx-grill` |
| 把当前任务按引用交接给另一个 agent 或干净新会话，只携带尚未落盘的增量信息 | `/handoff` |
| 从仓库已有契约与 `contexts/` 出发做深度调研，对关键论断做核验并写回结论 | `/ctx-research` |

### 人类注意力与交还

| 什么时候用 | 用哪个 |
|---|---|
| 想让 agent 交还给人类的结果对齐注意力：折叠常规检查、把需要拍板的事放前面、写一遍读懂的句子，精力低时可显式叠加 `/handback low`（核心正文可直接贴进 `AGENTS.md`） | `/handback` |
| 只是想问个问题、要一个查证过的只读回答，而不是让 agent 顺手改文件（只管这一回合，随后恢复正常） | `/just-ask` |

### 实验性 / 迭代中

| Skill | 当前状态 |
|---|---|
| `/long-horizon` | **仍在重构迭代，暂不作为主力推荐。** 当前版本设计偏简单，在真实长程任务中的实际效果尚不佳，先留在仓库内继续打磨。 |

按需组合技能时，用 `|` 表示把左侧的结果交给右侧。

```text
/adlc-doctor                        # 只读诊断仓库上下文与契约
/arch-doctor                        # 只读检查目录拓扑、反向依赖与死代码
/to-adlc <审计或评审意见>            # 把反复出现的 bug 拔高为设计与上下文重构
/fan-out <任务> | /handback         # 并行执行，最后整理成可直接拍板的交还汇报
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

### 仓库底座、代码结构与周期巡检

- **`/adlc-doctor`** 默认只读诊断（`lite`），检查缺失或冲突的规则、失效链接、指令截断风险，以及藏在提示词或包装 skill 里的隐性项目规则。经你确认后，`init` 按项目规模搭建脚手架，`deep` 则整理已有规则并核对原有约束是否保留。
- **`/arch-doctor`** 直接体检源码本身（`lite` 只读扫描目录布局、反向依赖、违反 SSOT 的重复实现和死代码），可在并行分支活跃时零搬迁安装自解释边界守卫（`guard`），或在干净窗口分波次重构归位（`align`）。
- **`/to-adlc`** 吃入 bug 列表、扫描报告或 PR 评审意见，先核实真伪并过滤噪音，再追查表面缺陷背后是否有反复出现的硬编码或上下文缺口，整理成高层重构提案。
- **`/automation`** 从想法出发设计新的周期性自动化，或者拿真实产出体检改写太吵、太长、没法拍板的现有自动化，重点对齐静默条件、权限边界、非可信输入隔离与 `/handback` 决策输出。

### 基于仓库契约的执行

- **`/fan-out`** 先校验单上下文经济学，再沿上下文耦合度而非工序拆分，自带 `research`、`implement`、`review` 三份操作手册（含独立反证环节），并**直接继承仓库 `WORKFLOW.md` / `REVIEW.md` / `verify/` 定义的单一验证预算**，避免层层叠加重复验证者。
- **`/ctx-grill`**（以及 `/ctx-research`）从 `AGENTS.md` 和 `contexts/` 出发，仓库已定下的约束直接引用而非重问重查。
- **`/handoff`** 通过引用既有持久工件来交接任务，只携带尚未落盘的增量与阻塞，并强制执行敏感信息脱敏。

### 人类交还与双语包

- **`/handback`** 与 `/handoff`（agent 交接给 agent）成对，是共享的 agent 交还人类底层原语：先按三类分拣信息（常规检查折叠、机械细节一行带过、把版面留给需要人拍板的事），再通过按需加载的 `areas/decisions.md`、`areas/prose.md`、`areas/chinese.md` 保证决策依据齐备且一遍读懂，精力不足时可显式开启 `/handback low`（`areas/lowband.md`）驾驶舱叠加档。**它只改变呈现方式，绝不淡化结论，也不移动授权边界。** 其无状态核心可直接贴进 `AGENTS.md` / `CLAUDE.md` 常驻生效。
- **`/just-ask`** 只覆盖一个只读回合：认真调查、给有据回答、绝不动文件。
- **语言包说明**：`skills/` 是英文事实源，也是安装命令发行的版本（中文回复时自动读取 `skills/handback/areas/chinese.md`）；`skills-zh/` 是结构 1:1 对应的中文阅读镜像。

> [!NOTE]
> **迭代中 / 后续规划**：
> - **重构 `/long-horizon`**：把目前过于简单的长程编排改造成真正可靠的规格与验证闭环。
> - **离线轨迹整固**：在任务间隙读取归档轨迹，提炼经人审核的改进建议并反哺回仓库基础（`AGENTS.md`、`contexts/`、`verify/`、`REVIEW.md`）。

## 参与贡献

给 Rondo 提交改动时，可以从这些文件开始。

- 常驻入口与全局红线：[`AGENTS.md`](./AGENTS.md)（`CLAUDE.md` 软链指向它）
- 持久化架构与技能契约：[`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- 确定性验证脚本：[`verify/README.md`](./verify/README.md)（`python3 verify/check.py` / `python3 verify/check.py --smoke`）

## 参考与协议

- [mattpocock/skills](https://github.com/mattpocock/skills)：本仓库的组织方式参考 Matt；`ctx-grill` 改编了它的 `grilling` 访谈引擎，`fan-out:review` 借鉴了其规范与规格对齐维度（MIT）。
- 基于 [MIT License](./LICENSE) 开源。
