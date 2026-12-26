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
  <b>Deutsch</b> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.uk.md">Українська</a> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo ist ein Open-Source-Terminalagent und eine Desktop-App, die die Coding-Agenten, für die du schon bezahlst, zu einem Team macht.** Claude Code mit deinem Claude-Abo, Codex mit deinem ChatGPT-Abo, Gemini CLI, Cursor CLI, GitHub Copilot CLI und 20 weitere, dazu jeder API-Schlüssel oder ein lokales Modell. Alle teilen eine Unterhaltung: Ist ein Abo am Limit, beendet das nächste Modell denselben Schritt.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code erreicht mitten in der Aufgabe sein Limit. Codex übernimmt denselben Schritt mit dem ganzen Verlauf, den Dateien und dem Plan.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>Änderung beauftragen, jeden Schritt sehen, Unerwünschtes zurücknehmen.</sub></p>

## Warum Codo

- **Bots, die selbstständig arbeiten.** Beschreibe die Aufgabe in eigenen Worten oder nimm einen der acht fertigen Bots. Der Bot läuft nach Zeitplan oder bei einem Ereignis (neue Datei, Webhook, E-Mail, Pull Request), schreibt Dateien, führt Befehle aus, baut eine Webseite und meldet sich über Telegram, Discord, Slack oder E-Mail. Mit Tageslimit für Hintergrundarbeit und Ruhezeiten.
- **Nie wieder am Limit hängen.** Claude Code ist aufgebraucht? Der Schritt geht an Codex, Gemini, deinen API-Schlüssel oder ein lokales Modell, mit der ganzen Unterhaltung.
- **Kein neues Abo.** Codo nutzt die offiziellen Kommandozeilen-Tools mit deinen bestehenden Abos und leitet dein Konto nicht über einen Proxy.
- **Agenten-Teams.** Antworten nebeneinander vergleichen, eine Leitung verteilt die Arbeit (jeder in seiner eigenen Git-Kopie), gegenseitiges Review, Abstimmung.
- **Skills, Office und Limits im Blick.** Fast 3000 fertige Skills, Präsentationen, Tabellen und Plakate aus einer Beschreibung, dazu die Anzeige, was vom Limit übrig ist.
- **Immer aktive Agenten.** `codo host` hält sie auf einem Server am Laufen, sie antworten über Telegram, Discord, Slack, WhatsApp, Signal und E-Mail.
- **MCP, Skills, Projektgedächtnis (Codo.md) und `/undo` für jede Änderung.**
- **Auch komplett lokal:** Ollama, LM Studio, vLLM oder jeder `/v1`-Endpunkt. Entwickelt in Europa.

<a name="install"></a>
## Installation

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

Weitere Wege (Nix, .deb- und .rpm-Pakete, Docker, Einzeldateien ohne Python): [README.md](../../README.md#install)

## Schnellstart

```bash
codo login            # wählen, wie Codo mit einem Modell spricht
cd dein-projekt
codo                  # interaktive Sitzung in diesem Ordner
codo ui               # das App-Fenster
codo team run "Ziel"  # ein Agenten-Team
```

Vollständige Doku (Englisch): **[README.md](../../README.md)** · Fragen und Ideen: [Discussions](https://github.com/DomaAI/Codo/discussions)

Wenn Codo dir ein Limit erspart, hilft ein ⭐ anderen Entwicklern, es zu finden.

---

Apache License 2.0. Entwickelt von MADD in Polen.
