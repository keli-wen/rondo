# 安装 Rondo

[English version](./INSTALL.md)

下面所有命令装的都是英文事实源 `skills/`（`v0.3.1`）。`skills-zh/` 是它的 1:1 中文阅读镜像，不作为单独发行版，见[用中文读这些 skill](#用中文读这些-skill)。

## 调用入口

选择一种安装方式即可。建议安装整套技能，让入口按需读取同一个包里的其他技能。

| 安装方式 | 如何调用 |
|---|---|
| Claude Code 插件 | `/rondo:rondo` |
| Codex 插件 | 输入 `$`，在技能列表里选择 `rondo:rondo` |
| Antigravity 插件 | `/rondo-rondo` |
| 普通技能 | 支持斜杠命令时用 `/rondo`，在 Codex 中输入 `$` 并选择 `rondo` |

## 安装为普通技能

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

## 第一次使用

选中入口后，输入“帮我看看这个项目怎么验证改动，先别改文件”。同一任务可以直接追问。更多例子见[快速开始](./README.zh-CN.md#快速开始)。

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
