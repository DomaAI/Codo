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
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <b>Italiano</b> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.uk.md">Українська</a> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo è un agente da terminale open source e un'app desktop che riunisce in un'unica squadra gli agenti di programmazione che paghi già.** Claude Code con il tuo abbonamento Claude, Codex con il tuo abbonamento ChatGPT, Gemini CLI, Cursor CLI, GitHub Copilot CLI e altri 20, più qualsiasi chiave API o un modello locale. Tutti condividono un'unica conversazione: quando un abbonamento arriva al limite, il modello successivo completa lo stesso passaggio.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code arriva al limite a metà del lavoro. Codex riprende lo stesso passaggio con tutta la cronologia, i file e il piano.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>Chiedi una modifica, segui ogni passaggio, annulla ciò che non va.</sub></p>

## Perché Codo

- **Bot che lavorano da soli.** Descrivi il compito con parole tue oppure scegli uno degli otto bot pronti. Il bot parte a un orario o a un evento (nuovo file, webhook, e-mail, pull request), scrive file, esegue comandi, crea una pagina web e ti aggiorna su Telegram, Discord, Slack o via e-mail. Con un limite giornaliero per il lavoro in background e ore di silenzio.
- **Mai più bloccati da un limite.** Claude Code è esaurito? Il passaggio va a Codex, Gemini, alla tua chiave API o a un modello locale, con tutta la conversazione.
- **Nessun nuovo abbonamento.** Codo usa gli strumenti ufficiali da riga di comando con gli abbonamenti che hai già e non fa passare il tuo account attraverso un proxy.
- **Squadre di agenti.** Confronta le risposte affiancate, un capo divide il lavoro (ognuno nella propria copia git), revisione incrociata, votazione.
- **Competenze, ufficio e limiti in vista.** Quasi 3000 competenze pronte, presentazioni, fogli e poster da una descrizione, e quanto resta del limite.
- **Agenti sempre attivi.** `codo host` li tiene in esecuzione su un server e rispondono su Telegram, Discord, Slack, WhatsApp, Signal ed e-mail.
- **MCP, skill, memoria di progetto (Codo.md) e `/undo` per ogni modifica.**
- **Anche completamente in locale:** Ollama, LM Studio, vLLM o qualsiasi endpoint `/v1`. Sviluppato in Europa.

<a name="install"></a>
## Installazione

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

Altri metodi (Nix, pacchetti .deb e .rpm, Docker, file singoli senza Python): [README.md](../../README.md#install)

## Primi passi

```bash
codo login            # scegli come Codo parla con un modello
cd tuo-progetto
codo                  # sessione interattiva in questa cartella
codo ui               # la finestra dell'app
codo team run "obiettivo" # una squadra di agenti
```

Documentazione completa (in inglese): **[README.md](../../README.md)** · Domande e idee: [Discussions](https://github.com/DomaAI/Codo/discussions)

Se Codo ti ha evitato un limite, una ⭐ aiuta altri sviluppatori a trovarlo.

---

Apache License 2.0. Sviluppato da MADD in Polonia.
