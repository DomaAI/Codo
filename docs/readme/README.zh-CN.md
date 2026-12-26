<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/hero/hero-dark.webp">
    <img src="../../assets/hero/hero-light.webp" width="100%" alt="Codo">
  </picture>
</p>

<p align="center">
  <a href="https://bymadd.pl/static/codo/mac/Codo.dmg"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/buttons/mac-dark.svg"><img src="../../assets/buttons/mac-light.svg" height="56" alt="macOS"></picture></a>
  <a href="https://github.com/DomaAI/Codo/releases/latest/download/CodoSetup-x64.exe"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/buttons/win-dark.svg"><img src="../../assets/buttons/win-light.svg" height="56" alt="Windows"></picture></a>
  <a href="#install"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/buttons/linux-dark.svg"><img src="../../assets/buttons/linux-light.svg" height="56" alt="Linux"></picture></a>
</p>

<p align="center">
  <a href="https://github.com/DomaAI/Codo/stargazers"><img src="https://img.shields.io/github/stars/DomaAI/Codo?style=social" alt="GitHub stars"></a>
  <a href="https://github.com/DomaAI/Codo/releases/latest"><img src="https://img.shields.io/github/v/release/DomaAI/Codo" alt="release"></a>
  <a href="https://github.com/DomaAI/Codo/releases"><img src="https://img.shields.io/github/downloads/DomaAI/Codo/total?label=downloads" alt="downloads"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-Apache_2.0-blue.svg" alt="Apache 2.0"></a>
</p>

<p align="center">
  <a href="../../README.md">English</a> ·
  <b>简体中文</b> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.uk.md">Українська</a> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo 是一个开源的终端智能体和桌面应用，把你已经付费的编程智能体组成一个团队。** 用你的 Claude 套餐运行 Claude Code，用 ChatGPT 套餐运行 Codex，还有 Gemini CLI、Cursor CLI、GitHub Copilot CLI 等 20 多个智能体，以及任意 API 密钥或本地模型。它们共享同一个对话：一个套餐用完额度时，下一个模型接着完成同一轮任务。

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code 在任务中途达到套餐上限，Codex 带着完整的历史、文件和计划接手同一轮。</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>提出修改，查看每一步和每处改动，不满意就撤销。</sub></p>

## 为什么选择 Codo

- **自己干活的机器人。** 用自己的话描述任务，或从八个现成的机器人中选择。机器人按计划或在事件发生时运行（新文件、Webhook、邮件、拉取请求），可以写文件、运行命令、搭建网页，并通过 Telegram、Discord、Slack 或邮件向你汇报。支持每日后台工作上限和免打扰时段。
- **不再被额度卡住。** Claude Code 用完了？任务自动转到 Codex、Gemini、你的 API 密钥或本地模型，对话完整保留。
- **无需新订阅。** Codo 通过官方命令行工具使用你现有的套餐，不代理你的账号。
- **智能体团队。** 并排比较答案、由负责人拆分任务（每人一个独立的 git 副本）、交叉评审、投票。
- **技能、办公和一目了然的限额。** 近 3000 个现成技能，一句描述即可生成演示文稿、表格和海报，还能看到限额还剩多少。
- **常驻智能体。** `codo host` 在服务器上持续运行，并在 Telegram、Discord、Slack、WhatsApp、Signal 和邮件中回复你。
- **MCP、技能、项目记忆（Codo.md）、`/undo` 撤销每次修改。**
- **完全本地也可以：** Ollama、LM Studio、vLLM 或任意 `/v1` 接口。

<a name="install"></a>
## 安装

```bash
# macOS / Linux
curl -fsSL https://github.com/DomaAI/Codo/releases/latest/download/install.sh | bash
# Homebrew
brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
```

```powershell
# Windows
irm https://github.com/DomaAI/Codo/releases/latest/download/install.ps1 | iex
scoop bucket add codo https://github.com/DomaAI/Codo; scoop install codo
```

其他方式（Nix、.deb 和 .rpm 软件包、Docker、无需 Python 的单文件）： [README.md](../../README.md#install)

## 快速开始

```bash
codo login            # 选择 Codo 如何连接模型
cd my-project
codo                  # 在此文件夹中开始会话
codo ui               # 打开应用窗口
codo team run "目标"    # 智能体团队
```

完整文档（英文）：**[README.md](../../README.md)** · 问题与想法：[Discussions](https://github.com/DomaAI/Codo/discussions)

如果 Codo 帮到了你，点一个 ⭐ 能让更多开发者发现它。

---

Apache License 2.0。由波兰的 MADD 开发。
