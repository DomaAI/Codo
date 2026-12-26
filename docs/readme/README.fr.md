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
  <b>Français</b> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.uk.md">Українська</a> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo est un agent de terminal open source et une application de bureau qui réunit en une équipe les agents de code que vous payez déjà.** Claude Code avec votre abonnement Claude, Codex avec votre abonnement ChatGPT, Gemini CLI, Cursor CLI, GitHub Copilot CLI et 20 autres, plus n'importe quelle clé d'API ou un modèle local. Tous partagent une même conversation : quand un abonnement atteint sa limite, le modèle suivant termine la même étape.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code atteint sa limite au milieu de la tâche. Codex reprend la même étape avec tout l'historique, les fichiers et le plan.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>Demande une modification, suis chaque étape, annule ce qui ne te convient pas.</sub></p>

## Pourquoi Codo

- **Des bots qui travaillent seuls.** Décrivez la tâche avec vos mots ou prenez l'un des huit bots prêts à l'emploi. Le bot tourne selon un planning ou sur un événement (nouveau fichier, webhook, e-mail, pull request), écrit des fichiers, lance des commandes, construit une page web et vous fait son rapport sur Telegram, Discord, Slack ou par e-mail. Avec une limite quotidienne pour le travail en arrière-plan et des heures de silence.
- **Plus jamais bloqué par une limite.** Claude Code est épuisé ? L'étape passe à Codex, Gemini, votre clé d'API ou un modèle local, avec toute la conversation.
- **Aucun nouvel abonnement.** Codo utilise les outils officiels en ligne de commande avec vos abonnements existants et ne fait pas passer votre compte par un proxy.
- **Des équipes d'agents.** Comparer les réponses côte à côte, un responsable qui répartit le travail (chacun dans sa propre copie git), relecture croisée, vote.
- **Compétences, bureau et limites visibles.** Près de 3 000 compétences prêtes, des présentations, tableurs et affiches à partir d’une description, et ce qu’il reste de ta limite.
- **Des agents toujours actifs.** `codo host` les fait tourner sur un serveur, ils répondent sur Telegram, Discord, Slack, WhatsApp, Signal et par e-mail.
- **MCP, skills, mémoire de projet (Codo.md) et `/undo` pour chaque modification.**
- **Aussi entièrement en local :** Ollama, LM Studio, vLLM ou n'importe quel point d'accès `/v1`. Développé en Europe.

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

Autres méthodes (Nix, paquets .deb et .rpm, Docker, fichiers uniques sans Python) : [README.md](../../README.md#install)

## Démarrage rapide

```bash
codo login            # choisir comment Codo parle à un modèle
cd votre-projet
codo                  # session interactive dans ce dossier
codo ui               # la fenêtre de l'application
codo team run "objectif" # une équipe d'agents
```

Documentation complète (en anglais) : **[README.md](../../README.md)** · Questions et idées : [Discussions](https://github.com/DomaAI/Codo/discussions)

Si Codo vous évite une limite, une ⭐ aide d'autres développeurs à le trouver.

---

Apache License 2.0. Développé par MADD en Pologne.
