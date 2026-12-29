<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header.svg" width="100%" alt="Rondo: in a rondo, the theme returns after every episode, never quite the same">
</picture>

[English README](./README.md)

**Rondo 是一套共 11 个正交 Skill 的 ADLC 方法论包，覆盖人机交互、分模式执行与仓库自我进化。** 你可以直接参考本仓库的设计，也可以[安装 skills](#安装)来改善日常人机对话、执行并行交付并持续瘦身你的代码库。

## ADLC 在 Rondo 里是什么意思

这里的 **Agentic Development Lifecycle（ADLC）** 指人和 agent 共同交付软件的全过程。人定意图、授权边界和验收标准；agent 负责查证、做原型、实现并拿出诚实证据。每次真实交付的经验沉淀回仓库，同时主动删掉过时规则与死代码，让下一次任务从更干净、更锋利的底座出发。

### 四部分如何配合（`5 + 3 + 2 + 1 = 11`）

回旋曲的主题在每段插曲后回归（`A → B → A′`）。Rondo 刻意把核心包封顶在 **11 个职责纯粹的 Skill**，并把**删除责任**绑定到每一次写入与体检边界，防止规则与代码悄悄堆积：

- **人机交互与思考（`H` · 5 个）**——不用背操作手册就能精准控场：`/just-ask`（单轮只读刹车）、`/teach`（沿着真实数据流渐进讲懂 + 查 git/PR 历史考古）、`/zoom-out`（放下当前解法审视目标、隐含假设与标准工业术语，零重构偏置）、`/grill-me`（低能耗对齐，只问改变方向的人类取舍，视觉/行为分叉甩给原型）、`/handback`（白话重讲、决策校准与 `/handback low`）。同时通过构建期同步把精简版「共享输出原则」内嵌进其余每个 Skill，保证基础可读性默认生效。
- **设计与执行（`B` · 3 个）**——从模糊想法平稳落地：`/prototype`（与生产隔离的一次性实物原型，靠直接观察定方向）、`/fan-out`（严格区分 **Explore** 无先验探索、**Execute** 先锁契约协同实现、**Review** 独立审查三种派单模式）、`/handoff`（带新鲜度时间戳与脱敏的引用式交接）。
- **仓库基础与瘦身（`A` · 2 个）**——体检、守卫并主责删旧：`/adlc-doctor`（指令与契约体检、模型升级 Unhobbling 删 no-op 散文）、`/arch-doctor`（按 `git log` 热点切入的代码拓扑体检、边界守卫与死代码/单调用方包装删除）。
- **轨迹提炼与复利（`A′` · 1 个）**——收口闭环：`/distill` 从刚结束的会话、多会话轨迹、PR 审查、用户反馈波次或反复出现的 bug 中提纯耐久改进，路由到代码/检查、`contexts/` 决策公理或 Skill，并同次删掉被替代的旧规则（零产出亦是成功）。

```mermaid
flowchart LR
  H["人机交互 (H)<br/>/just-ask · /teach · /zoom-out · /grill-me · /handback"]
  B["设计与执行 (B)<br/>/prototype · /fan-out · /handoff"]
  A["仓库基础 (A)<br/>/adlc-doctor · /arch-doctor"]
  AP["复利提纯 (A′)<br/>/distill"]

  A --> B
  B --> AP
  AP --> A
  H -.-> A
  H -.-> B
  H -.-> AP
```

## 安装

安装的是 11 个英文事实源 skills（`v0.3.0`）。项目沿用自己的规则与检查。可以用 `/adlc-doctor` 先做一次只读体检，也可以直接从日常交互命令开始用。

```bash
npx skills@latest add keli-wen/rondo
```

这会安装无命名空间的普通 skills（`/just-ask`、`/teach`、`/zoom-out`、`/grill-me`、`/handback`、`/prototype`、`/fan-out`、`/handoff`、`/adlc-doctor`、`/arch-doctor`、`/distill`）。也可以按 plugin 方式安装到 `rondo` 命名空间下：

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

Antigravity（自动生成带 `rondo-*` 前缀的插件包到 `~/.gemini/config/plugins/rondo`）：

```bash
python3 scripts/build-agy-plugin.py
```

全局安装、项目安装与从 `devai@dev-skills` 迁移步骤见[完整安装说明](./INSTALL.zh-CN.md)。

## Skills（11 个核心）

### 人机交互与思考（`H` · 5 个）

| 当你脑子里闪过…… | 敲哪个 |
|---|---|
| “我就问问，查完直答，千万别动手改东西” | `/just-ask` |
| “给我讲懂这块怎么跑的、当初为什么这么写（查 git/PR 记录，别瞎猜）” | `/teach` |
| “等等，我们是不是想错问题或背着错误假设？这在工业界标准叫啥？” | `/zoom-out` |
| “动工前还有哪些真正改方向的取舍需要我拍板？” | `/grill-me` |
| “说人话重讲一遍” / “太累了，切 `/handback low`” | `/handback` |

### 设计与执行（`B` · 3 个）

| 什么时候用 | 敲哪个 |
|---|---|
| 靠文字聊不出 UI、布局、状态机或行为手感，想先看一个与生产隔离的一次性实物原型 | `/prototype` |
| 需要多代理并行，并严格区分 **Explore**（无先验发散）、**Execute**（先锁契约实现）、**Review**（独立审查）模式 | `/fan-out` |
| 把任务所有权按引用交接给另一个 agent 或干净新会话，带新鲜度时间戳并脱敏密钥 | `/handoff` |

### 仓库基础与瘦身（`A` · 2 个）

| 什么时候用 | 敲哪个 |
|---|---|
| 对仓库 ADLC 指令与契约做只读诊断（`lite`）、按比例初始化（`init`），或无损重构与模型升级减负（`deep`） | `/adlc-doctor` |
| 按 `git log` 热点体检代码结构与死代码（`lite`）、零搬家装轻量边界守卫（`guard`），或先删后建分波次对齐（`align`） | `/arch-doctor` |

### 复利提纯（`A′` · 1 个）

| 什么时候用 | 敲哪个 |
|---|---|
| 结束一段会话、PR 审查、反馈波次或反复故障后，提纯耐久改进送进代码/检查、`contexts/` 或 Skill，同时删掉被替代的旧规则 | `/distill` |

## 明确的删除归属（反沉积）

加规则或加代码总是显得安全，删东西却显得有风险。Rondo 把删除明确绑定在每一层：

- **死代码、单调用方包装、平行副本** → `/arch-doctor`（先删后建与删除测试）+ 仓库 `SIMPLIFY.md`。
- **被推翻的旧结论 & 已被代码/检查强制的散文规则** → `/distill`（写新必删旧）。
- **臃肿的 `AGENTS.md` 与模型升级后失效的 no-op 规则** → `/adlc-doctor`（Unhobbling 减负，以常驻字节净减少为标尺）。
- **一次性试错产物与废话表达** → `/prototype`（独立临时隔离）+ `/handback` / 共享输出原则。

## 怎样选取脚手架

主力模型大升级后，选几项有代表性的历史任务，在权限与验收标准不变的前提下一次拿掉一个流程辅助。只要结果不掉，就果断退役它。

[仓库契约规范](./skills-zh/adlc-doctor/references/contracts.md)切分五项正交职能，而非强凑五个根文件名：

| 要回答的问题 | 常见位置 |
|---|---|
| 哪些行为和约束必须保留？ | `AGENTS.md` 指路，`contexts/` 或已有领域文档写明细节 |
| 何时检查、检查多深、何时结束？ | 现有 CI、工作流脚本，必要时加 `WORKFLOW.md` |
| 如何复现结果？检查有哪些盲区？ | 测试、`verify/` 和 `verify/README.md` |
| 结合变更和证据，什么问题会阻止合并？ | 评审规则或 `REVIEW.md`，按需拆出 `SIMPLIFY.md` |
| 用户界面遵循什么风格？ | 有界面时参考设计系统或 `DESIGN.md` |

### 双语包与共享输出原则同步

- `skills/` 是所有安装渠道发行的英文事实源（中文回复时自动读取 `skills/handback/areas/chinese.md`）；`skills-zh/` 是结构 1:1 对应的中文阅读镜像。
- 除 `handback` 外，每个 Skill 都通过 `python3 scripts/sync-shared-output.py` 内嵌 [`contexts/shared-output-principle.md`](./contexts/shared-output-principle.md) 中的精简人类输出原则（由 CI 校验一致性），即使单独安装单个 Skill 也能原生生效。

## 参与贡献

- 常驻入口与全局红线：[`AGENTS.md`](./AGENTS.md)（`CLAUDE.md` 软链指向它）
- 持久化架构与技能契约：[`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- 确定性验证脚本：[`verify/README.md`](./verify/README.md)（`python3 verify/check.py`）

## 参考与协议

- [mattpocock/skills](https://github.com/mattpocock/skills)：启发了 `/grill-me` 的访谈机制、`/fan-out` review 的规范与规格对齐维度以及精简编写原则（MIT）。
- [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)：启发了基于历史记录的动机考古、渐进式机制讲解、一次性原型、隐含前提审问与代码/散文减法纪律。
- 基于 [MIT License](./LICENSE) 开源。
