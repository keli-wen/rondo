<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img src="./assets/header.svg" width="100%" alt="Rondo: in a rondo, the theme returns after every episode, never quite the same">
</picture>

[English README](./README.md)

面向 **Agentic 开发生命周期（ADLC）** 的两层技能体系：先把仓库建好、理顺根基，再在其上跑实证驱动的执行流。

## 为什么分成两层——而且 Setup 层比 Execution 层更重要

围绕「怎么执行」的 agent skills 已经非常多：循环编排、多代理扇出、方案追问、编码剧本。但把这些执行技能直接扔进一个混乱的仓库里，它们往往只会烧掉大量 token、反复重问已经定下的事、在不同规则之间打架。**Execution 层只有在整理好的 Agent-Native 仓库之上，才能真正跑出效果。**

更关键的是：**一个更好的仓库 Setup，本身就是 ADLC 与跨轮次自我进化（self-improvement）最核心的部分。** 你每厘清一条契约、每堵住一个高频暗坑、每沉淀一份已验证结论，都会让第 `N+1` 次运行天然比第 `N` 次更稳——靠的是清晰、进版本控制的显式脚手架与非侵入式诊断，而不是隐性 prompt hack 或特定 harness 绑定。

Rondo 将回旋曲曲式（`A → B → A' → C → A''`）明确拆为上下两层：

- **第一步 · 仓库 Setup 与根基层（母题 `A` · 最核心）**：诊断、初始化并持续强化仓库本身（`/adlc-doctor`、`/to-ctx`），建立精悍不截断的 `AGENTS.md`、渐进式披露的 `contexts/`、分层门禁 `WORKFLOW.md`、可运行 `verify/` 与本仓校准的 `REVIEW.md`。
- **第二步 · 执行与交付层（插部 `B、C` · 运行在 `A` 之上）**：基于第一步建好的仓库根基，开展深度调研、方案拷问、并行派发与长程自主交付（`/ctx-research`、`/ctx-grill`、`/fan-out`、`/long-horizon`、`/handoff`），并由人类注意力协议（`/lowband`、`/readout`、`/just-ask`）包覆全程。

![Rondo 两层 ADLC 架构](./assets/overview.zh-CN.svg)

## 安装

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

装进 agent 的是英文事实源 `skills/`；仓库里的 `skills-zh/` 是它的 1:1 中文阅读镜像，技能名称与目录结构一一对应。

## 两步起步

1. **第一步：先把仓库 Setup 好（从零改动诊断开始）**——在任意代码库跑 `/adlc-doctor`，纯只读体检截断风险、隐性包装 hack 与跨契约冲突。空白仓库跑 `/adlc-doctor init` 按需初始化最小脚手架；已有膨胀或冲突规则的仓库跑 `/adlc-doctor deep` 做多代理无损重构。
2. **第二步：在整洁的仓库上跑执行层**——基于仓库契约运行 `/ctx-grill` 与 `/ctx-research`，用 `/fan-out` 做并行派发，用 `/long-horizon` 推长程目标；每轮收尾用 `/to-ctx` 把经过验证的结论反哺回第一步，让仓库越跑越强。

## Skills

### 第一步 · 仓库 Setup 与根基层（母题 `A` —— 从这里开始）

负责把任意仓库改造成 Agent-Native 仓库，并将跨轮次经验持续沉淀回仓库本身。

| 什么时候用 | 用哪个 |
|---|---|
| 对现有仓库做只读体检（`lite`）、为空白仓库按需初始化 ADLC 脚手架（`init`），或对臃肿/冲突的契约做无损重构收敛（`deep`） | `/adlc-doctor` |
| 把对话中验证过的结论归档回唯一权威位置（领域规格与决策进 `contexts/`，全局红线/审查暗坑/检查菜单更新各自顶层契约） | `/to-ctx` |

### 第二步 · 执行与交付层（插部 `B、C` —— 建立在整洁仓库之上）

依托第一步建好的契约、`contexts/` 与 `verify/` 基线，稳定执行研究、规划、并行实现与长程交付。

| 什么时候用 | 用哪个 |
|---|---|
| 目标值得持续自主执行数小时：第一道闸对齐仓库 `WORKFLOW.md` 与 `verify/README.md`、签定三层模型策略，跑完后审阅实时看板 | `/long-horizon` |
| 从仓库已有契约与 `contexts/` 出发做深度调研，对关键论断做对抗核验并写回结论 | `/ctx-research` |
| 敲定方案前按「会不会改方向」逐个追问，仓库文档已定下的事直接引用、绝不重问 | `/ctx-grill` |
| 把任务拆给多个 subagent 并行——先判断经济性，再沿上下文耦合度切分，并继承仓库的单源验证预算 | `/fan-out` |
| 把当前任务按引用交接给另一个 agent 或干净新会话，只携带尚未落盘的增量信息 | `/handoff` |

### 人类注意力协议（包覆第二步）

| 什么时候用 | 用哪个 |
|---|---|
| 精力见底但工作还得推进：把信息消化与安全小决策交给 agent，每轮最多只带回一个带推荐项的二选一 | `/lowband` |
| 读 agent 回复很费劲：要求一句话只说一件事、动作落在动词里、不确定性绑在对应结论上（正文可直接贴进 `AGENTS.md`） | `/readout` |
| 只是想问个问题、要一个查证过的只读回答，而不是让 agent 顺手改文件——只管这一回合，随后恢复正常 | `/just-ask` |

原子件支持用管道从左向右组合；依赖严格单向向下，永不成环：

```text
/adlc-doctor                        # 第一步：先跑只读仓库诊断
/adlc-doctor init                   # 第一步：按需初始化 ADLC 脚手架
/ctx-research <题目> | /to-ctx      # 第二步 → 第一步：调研并反哺仓库记忆
/fan-out <任务> | /to-ctx           # 第二步 → 第一步：并行执行并沉淀结论
```

## 🧭 设计哲学

### 第一步深潜：显式脚手架与诊断，绝不做隐性 hack

很多仓库的 agent 配置最终都会滑向隐性 hack：越堆越长直到被宿主静默截断的指令大文件、经过三四层跳转的 `<repo>-dev` 万能中转 skill，或者与 linter 重复的冗长教条。

Rondo 坚持相反的路径——**清晰、可审计的脚手架与加分型诊断**：

- **切分五项正交职能，而不是强凑五个根文件名**（完整规范见 [`skills-zh/adlc-doctor/references/contracts.md`](./skills-zh/adlc-doctor/references/contracts.md)）：

| 职能 | 权威载体 | 负责内容 |
|---|---|---|
| **1. 常驻身份与路由** | `AGENTS.md` / `CLAUDE.md` | 仓库定位、5–7 条高后果全局红线、分组的一跳场景路由、必备命令与环境陷阱（`< 120 行`、`< 8 KB`） |
| **2. 构建期领域记忆** | `contexts/` + `CONTEXT_MAP.md` | 模块规格、架构边界、向后兼容契约、决策依据 |
| **3. 分层调度与收敛** | `WORKFLOW.md` + 可执行流 | 按「爆炸半径 × 阶段 / DAG 节点角色」分层验证与审查，将快速预览迭代、纯运维解阻与合 PR 终审解耦，落实 Critic/Judge 分离与 `1 + 1` Scope-Frozen 收敛 |
| **4. 可复现的实证检查** | `verify/` + `verify/README.md` | 可运行检查（`unit`、`mock`、`integration`、`gate`）与隔离 `smoke` 环境，写明耗时与显式盲区 |
| **5. Diff 裁决与风格** | `REVIEW.md` *（按需配 `SIMPLIFY.md`、`DESIGN.md`）* | 本仓高频故障先验、真实线上事故 `BLOCKER` 底线、非阻塞静音单、测试充分性与落层裁决，以及删机制优于打补丁的减法出口 |

- **有独立读者或触发时机才拆文件**：绝不用根目录 markdown 数量衡量仓库成熟度。小型库或 skill 仓库有 `AGENTS.md`、`contexts/CONTEXT_MAP.md` 与 `verify/README.md` 就足够，不必硬造空壳文件。
- **单向优先级铁律**：`AGENTS.md > verify/ > REVIEW.md > DESIGN.md > SIMPLIFY.md`。每条减法或静音规则写明适用边界，避免不同阶段的 agent 反复拉锯。
- **`/adlc-doctor` 的两步工作流**：
  1. **只读诊断（`lite`，默认）**：测算常驻入口体积与截断风险，抓出 `<repo>-dev` 隐性包装 hack、死链、平铺耦合大表与跨契约冲突；若仓库尚无配置，则汇报 ADLC 准备度缺口。
  2. **按需改造（经确认后进入 `init` 或 `deep`）**：`init` 先摸排真实技术栈、CI 与风险面，只提议当前成熟度配得上的最小脚手架；`deep` 并行扇出只读审计、执行四场景冲突探针推演、把细则无损迁回唯一归属处，并派干净上下文核验零规则遗失。

### 第二步深潜：建立在第一步之上的执行层

当第一步的仓库基线就位后，第二步的每个执行 skill 都能成倍放大收益：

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

- **`/lowband`** 在精力不足时持续生效：agent 吸收探索噪声、自行拍板安全可逆的小事，每轮最多带回一个会影响方向的二选一并附推荐项。**信息处理可以移向 agent，授权边界永不移动。**
- **`/readout`** 解决的是句子密度而不是篇幅：一句话只说一件事、动作落在动词里、已知信息在前、不确定性绑在所属结论上。每条规则写清它替读者省下的理解成本，而非堆砌禁用词清单，因此既可以 `/readout` 调用，也可以整段贴进 `AGENTS.md` / `CLAUDE.md` 常驻生效。**它只管怎么说，绝不替你淡化结论。**
- **`/just-ask`** 只覆盖一个只读回合：认真调查、给有据回答、绝不动文件。
- **语言包说明**：`skills/` 是英文事实源，也是安装命令发行的版本（中文回复时自动读取 `skills/readout/references/chinese.md`）；`skills-zh/` 是结构 1:1 对应的中文阅读镜像。

> [!NOTE]
> **后续规划（TODO）**：
> - **离线轨迹整固（Dreaming）**：在长跑间隙读取归档的 `.long-horizon/` 轨迹（`events.jsonl`、`log.md`、`ledger.json`），提炼经人审核的改进建议并反哺回第一步（`AGENTS.md`、`contexts/`、`verify/`、`REVIEW.md`）。
> - **两层组合范例集**：按不同仓库规模整理真实 ADLC 端到端示例。

## 自举实践与参与贡献

`keli-wen/rondo` 自身也按同等克制的第一步基线组织：

- 常驻入口与全局红线：[`AGENTS.md`](./AGENTS.md)（`CLAUDE.md` 软链指向它）
- 持久化架构与技能契约：[`contexts/CONTEXT_MAP.md`](./contexts/CONTEXT_MAP.md)
- 确定性验证脚本：[`verify/README.md`](./verify/README.md)（`python3 verify/check.py` / `python3 verify/check.py --smoke`）

## 参考与协议

- [mattpocock/skills](https://github.com/mattpocock/skills)：本仓库的组织方式参考 Matt；`ctx-grill` 改编了它的 `grilling` 访谈引擎，`fan-out:review` 借鉴了其规范与规格对齐维度（MIT）。
- 基于 [MIT License](./LICENSE) 开源。
