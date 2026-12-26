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
  <a href="README.ja.md">日本語</a> ·
  <b>한국어</b> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.uk.md">Українська</a> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo는 이미 구독 중인 코딩 에이전트를 하나의 팀으로 묶어 주는 오픈 소스 터미널 에이전트이자 데스크톱 앱입니다.** Claude 구독으로 Claude Code를, ChatGPT 구독으로 Codex를, 그리고 Gemini CLI, Cursor CLI, GitHub Copilot CLI 외 20개 에이전트와 모든 API 키, 로컬 모델까지 사용할 수 있습니다. 모두가 하나의 대화를 공유하므로, 한 구독이 한도에 도달하면 다음 모델이 같은 단계를 마무리합니다.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code가 작업 도중 한도에 도달합니다. Codex가 전체 기록, 파일, 계획을 그대로 이어받아 같은 단계를 계속합니다.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>변경을 요청하고, 모든 단계를 확인하고, 마음에 들지 않으면 되돌리세요.</sub></p>

## 왜 Codo인가

- **스스로 일하는 봇.** 하고 싶은 일을 평소 말로 설명하거나 준비된 8가지 봇 중 하나를 고르세요. 봇은 일정에 따라 또는 이벤트(새 파일, 웹훅, 이메일, 풀 리퀘스트)가 생기면 실행되어 파일을 쓰고, 명령을 실행하고, 웹 페이지를 만들고, Telegram, Discord, Slack 또는 이메일로 보고합니다. 백그라운드 작업의 일일 한도와 방해 금지 시간도 설정할 수 있습니다.
- **더 이상 한도에 막히지 않습니다.** Claude Code를 다 썼나요? 대화 전체를 가지고 Codex, Gemini, 내 API 키 또는 로컬 모델로 넘어갑니다.
- **새 구독이 필요 없습니다.** Codo는 공식 명령줄 도구를 기존 구독 그대로 사용하며, 계정을 프록시로 우회시키지 않습니다.
- **에이전트 팀.** 답변을 나란히 비교하고, 리더가 작업을 나누며(각자 자신의 git 복사본에서), 서로 리뷰하고 투표합니다.
- **스킬, 오피스, 한눈에 보이는 한도.** 약 3,000개의 준비된 스킬, 설명 하나로 만드는 프레젠테이션·스프레드시트·포스터, 그리고 남은 한도까지 보여요.
- **항상 켜져 있는 에이전트.** `codo host`로 서버에서 에이전트를 계속 실행하고, Telegram, Discord, Slack, WhatsApp, Signal, 이메일로 답하게 할 수 있습니다.
- **MCP, 스킬, 프로젝트 메모리(Codo.md), 모든 변경에 대한 `/undo`.**
- **완전한 로컬 실행도 가능:** Ollama, LM Studio, vLLM 또는 모든 `/v1` 엔드포인트. 유럽에서 만들었습니다.

<a name="install"></a>
## 설치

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

다른 설치 방법 (Nix, .deb 및 .rpm 패키지, Docker, Python 없이 실행되는 단일 파일): [README.md](../../README.md#install)

## 빠른 시작

```bash
codo login            # Codo가 모델과 대화하는 방법 선택
cd my-project
codo                  # 이 폴더에서 대화형 세션
codo ui               # 앱 창
codo team run "목표"    # 에이전트 팀
```

전체 문서(영어): **[README.md](../../README.md)** · 질문과 아이디어: [Discussions](https://github.com/DomaAI/Codo/discussions)

Codo 덕분에 한도에서 벗어났다면 ⭐ 하나가 다른 개발자들이 Codo를 찾는 데 도움이 됩니다.

---

Apache License 2.0. 폴란드의 MADD가 만들었습니다.
