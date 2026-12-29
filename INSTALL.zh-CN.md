# 安装 Rondo

[English version](./INSTALL.md)

下面所有命令装的都是英文事实源 `skills/`（`v0.3.0`，11 个核心 skill）。`skills-zh/` 是它的 1:1 中文阅读镜像，不作为单独发行版，见[用中文读这些 skill](#用中文读这些-skill)。

## 安装为普通 skills

这种方式适用于 `skills` CLI 支持的各种 agent。安装后没有 plugin 命名空间，直接使用 `/just-ask`、`/teach`、`/zoom-out`、`/grill-me`、`/handback`、`/prototype`、`/fan-out`、`/handoff`、`/adlc-doctor`、`/arch-doctor` 与 `/distill`。

### 安装到当前项目

```bash
npx skills@latest add keli-wen/rondo
```

### 全局安装

加上 `-g`，让这些 skill 在所有项目中可用：

```bash
npx skills@latest add keli-wen/rondo -g
```

如果只想安装给某个 agent，可以使用 `-a`，例如 `-a codex`、`-a claude-code` 或 `-a gemini-cli`。

## 安装为 plugin

Plugin 会把整套 skills 放在 `rondo` 命名空间下。例如，`/adlc-doctor` 变成 `/rondo:adlc-doctor`，`/handback` 变成 `/rondo:handback`。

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

Antigravity（AGY，自动生成带 `rondo-*` 前缀的插件包，在 AGY 扁平技能空间里保持分组且避免撞名）：

```bash
python3 scripts/build-agy-plugin.py
```

这些都是普通终端命令，不必先进入 Codex 或 Claude Code 的交互会话。

## 安装后的第一条命令（先做第一步 Setup）

在任意代码库里先跑一次纯只读的 ADLC 根基诊断（零改动）：

```text
/adlc-doctor
```

若仓库已有 `AGENTS.md` 或 `CLAUDE.md`，Rondo 会体检截断风险、场景路由、no-op 散文、隐性包装 hack 与跨契约冲突，并提供 `/adlc-doctor deep` 无损重构与减负方案；若仓库尚未配置，则会汇报准备度缺口并提议用 `/adlc-doctor init` 生成恰如其分的最小脚手架。等仓库根基理顺后，人机交互、执行与提纯技能（`/just-ask`、`/teach`、`/zoom-out`、`/grill-me`、`/prototype`、`/fan-out`、`/handoff`、`/handback`、`/distill`）即可形成完整闭环。

## 从 devai 迁移

Rondo 替换了旧的 `devai` 插件命名空间与 `dev-skills` marketplace 名称。已有安装不会自动变成 `rondo@rondo`，请按以下命令替换（若 Claude Code 原先装在 project 或 local scope，在卸载和安装命令上都加上对应的 `--scope project` 或 `--scope local`）：

Codex：

```bash
codex plugin remove devai@dev-skills
codex plugin marketplace remove dev-skills
codex plugin marketplace add keli-wen/rondo
codex plugin add rondo@rondo
```

Claude Code：

```bash
claude plugin uninstall devai@dev-skills
claude plugin marketplace remove dev-skills
claude plugin marketplace add keli-wen/rondo
claude plugin install rondo@rondo
```

通过 `npx skills` 安装普通 skill 的用户继续使用 `/adlc-doctor`、`/handoff`、`/handback` 等无命名空间名称，重新运行 `npx skills@latest add keli-wen/rondo` 即可获取最新更新。

命令细节见 [Codex 插件参考](https://learn.chatgpt.com/docs/developer-commands#codex-plugin)、[Codex marketplace 指南](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)与 [Claude Code 插件参考](https://code.claude.com/docs/en/plugins/cli-reference)。

## 用中文读这些 skill

`skills-zh/` 里是每个 skill 1:1 对应的中文镜像，名称相同。它的用途是让中文用户直接读懂每条规则；agent 本身并不需要它。英文包在回复时本来就跟随用户的语言，中文特有的写作规则也内置在 `skills/handback/areas/chinese.md`。

镜像跟着 `skills/` 走，没有专属安装路径。要装也拦不住，但它和英文包的 skill 重名，装另一个之前请先移除这一个。
