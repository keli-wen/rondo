<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header.svg" width="100%" alt="Rondo: in a rondo, the theme returns after every episode, never quite the same">
</picture>

[English README](./README.md)

**Rondo 让你用更少的注意力，和 AI 一起完成更多开发工作。**

说清目标和限制，剩下的交给 Rondo。它会先查证，自己验证结果，只把会影响方向的取舍留给你。

## 快速开始

[安装 Rondo](./INSTALL.zh-CN.md) 后，在项目里选择 [`/rondo:rondo`](./skills-zh/rondo/SKILL.md)，接着写你想做的事。下面以 Claude Code 插件为例，其他平台的[入口写法](./INSTALL.zh-CN.md#调用入口)略有不同。

```text
/rondo:rondo 每次重试都会收到两条通知。先查清原因，暂时别改代码。
```

Rondo 会追踪重试过程，说明第二条通知从哪里来、还有什么没能确认，然后停下。想让它动手时，直接接着说“修好它，再加个回归测试”。同一任务的追问省去命令即可。

## 什么时候用

| 你想做的事 | Rondo 会怎么做 |
|---|---|
| “改一下按钮上的错别字。” | 直接修改并检查结果。 |
| “这个表单自动保存和手动提交两种方式都做出来让我试试。” | 用隔离原型演示两种行为，等你选定再改正式代码。 |
| “CI 日报太吵了，全部通过就别提醒我。” | 根据现有指令和报告调整提醒条件，保留巡检本身失败时的告警。 |

## 按需使用单个技能

入口会按需加载下面的技能。熟悉某个技能后，也可以直接调用。表里用的是普通安装下的名称。

| 我想…… | 技能 |
|---|---|
| 只查证并回答，不做改动 | [`/just-ask`](./skills-zh/just-ask/SKILL.md) |
| 沿着实际代码和历史记录弄懂设计 | [`/teach`](./skills-zh/teach/SKILL.md) |
| 退一步，检查我们是不是想错了问题 | [`/zoom-out`](./skills-zh/zoom-out/SKILL.md) |
| 开工前只讨论会改变方向的取舍 | [`/grill-me`](./skills-zh/grill-me/SKILL.md) |
| 用白话重讲，点明需要我决定什么 | [`/handback`](./skills-zh/handback/SKILL.md) |
| 先试一下交互，再决定怎么做 | [`/prototype`](./skills-zh/prototype/SKILL.md) |
| 让多个 agent 独立探索、并行实现或交叉审查 | [`/fan-out`](./skills-zh/fan-out/SKILL.md) |
| 把工作交给另一个会话或负责人 | [`/handoff`](./skills-zh/handoff/SKILL.md) |
| 设计周期任务，或调整太吵的自动化报告 | [`/automation`](./skills-zh/automation/SKILL.md) |
| 查找仓库指令冲突和验证缺口 | [`/adlc-doctor`](./skills-zh/adlc-doctor/SKILL.md) |
| 排查模块边界和多余代码 | [`/arch-doctor`](./skills-zh/arch-doctor/SKILL.md) |
| 从已完成的工作中找出值得长期保留的改进 | [`/distill`](./skills-zh/distill/SKILL.md) |

## 设计思路

回旋曲的主题会反复出现。Rondo 也希望每次任务都能改善下一次协作。比如，把反复出现的故障变成一条检查，再用 `/automation` 约定什么时候需要提醒人。人和 agent 如何分工，详见 [ADLC 架构说明](./contexts/adlc-architecture.md)。

<details>
<summary>仓库维护、检查与双语同步</summary>

### 明确的删除归属（反沉积）

加规则或加代码总是显得安全，删东西却显得有风险。Rondo 把删除明确绑定在每一层：

- **死代码、单调用方包装、平行副本** → `/arch-doctor`（先删后建与删除测试）+ 仓库 `SIMPLIFY.md`。
- **被推翻的旧结论 & 已被代码/检查强制的散文规则** → `/distill`（写新必删旧）。
- **臃肿的 `AGENTS.md` 与模型升级后失效的 no-op 规则** → `/adlc-doctor`（Unhobbling 减负，以常驻字节净减少为标尺）。
- **一次性试错产物与废话表达** → `/prototype`（独立临时隔离）+ `/handback` / 共享输出原则。

### 怎样选取脚手架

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

</details>

## 参与贡献

- 常驻入口与全局红线：[`AGENTS.md`](./AGENTS.md)（`CLAUDE.md` 软链指向它）
- 持久化架构与技能契约：[`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- 确定性验证脚本：[`verify/README.md`](./verify/README.md)（`python3 verify/check.py`）

## 参考与协议

- [mattpocock/skills](https://github.com/mattpocock/skills)：启发了 `/grill-me` 的访谈机制、`/fan-out` review 的规范与规格对齐维度以及精简编写原则（MIT）。
- [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)：启发了统一入口的按需选择机制、基于历史记录的动机考古、渐进式机制讲解、一次性原型、隐含前提审问与代码/散文减法纪律。
- 基于 [MIT License](./LICENSE) 开源。
