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
  <a href="README.zh-CN.md">简体中文</a> ·
  <b>日本語</b> ·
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

**Codo は、すでに契約しているコーディングエージェントをひとつのチームにする、オープンソースのターミナルエージェント兼デスクトップアプリです。** Claude のプランで Claude Code、ChatGPT のプランで Codex、さらに Gemini CLI、Cursor CLI、GitHub Copilot CLI など 20 以上のエージェント、任意の API キーやローカルモデルにも対応。ひとつのプランが上限に達しても、次のモデルが同じターンをそのまま引き継ぎます。

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>作業の途中で Claude Code がプランの上限に到達。Codex が履歴、ファイル、計画ごと同じターンを引き継ぎます。</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>変更を頼み、すべての手順を確認し、気に入らない変更は取り消せます。</sub></p>

## Codo を選ぶ理由

- **自分で働くボット。** 仕事を自分の言葉で説明するか、8 種類の用意されたボットから選びます。ボットはスケジュールやイベント（新しいファイル、Webhook、メール、プルリクエスト）で動き、ファイルを書き、コマンドを実行し、ウェブページを作り、Telegram、Discord、Slack、メールで報告します。バックグラウンド作業の 1 日あたりの上限と静かな時間帯も設定できます。
- **上限で止まらない。** Claude Code の上限に達したら、Codex、Gemini、API キー、ローカルモデルへ会話ごと自動で切り替え。
- **新しいサブスクリプション不要。** 公式 CLI を通じて今のプランをそのまま使い、アカウントをプロキシしません。
- **エージェントチーム。** 回答の並列比較、リーダーによる分担（各自が専用の git コピー）、相互レビュー、投票。
- **スキル、オフィス、上限の表示。** 約3000のスキル、説明1つで作れるプレゼン・表計算・ポスター、そして上限の残りがひと目でわかります。
- **常駐エージェント。** `codo host` でサーバー上に常駐し、Telegram、Discord、Slack、WhatsApp、Signal、メールで応答。
- **MCP、スキル、プロジェクトメモリ（Codo.md）、すべての編集を `/undo` で元に戻せます。**
- **完全ローカルも可能：** Ollama、LM Studio、vLLM、任意の `/v1` エンドポイント。

<a name="install"></a>
## インストール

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

その他の方法（Nix、.deb / .rpm パッケージ、Docker、Python 不要の単一ファイル）: [README.md](../../README.md#install)

## クイックスタート

```bash
codo login            # モデルへの接続方法を選ぶ
cd my-project
codo                  # このフォルダでセッション開始
codo ui               # アプリのウィンドウを開く
codo team run "目標"    # エージェントチーム
```

詳しいドキュメント（英語）：**[README.md](../../README.md)** · 質問とアイデア：[Discussions](https://github.com/DomaAI/Codo/discussions)

Codo が役に立ったら、⭐ を付けると他の開発者にも届きます。

---

Apache License 2.0。ポーランドの MADD が開発しています。
