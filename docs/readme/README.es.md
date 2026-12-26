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
  <b>Español</b> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.uk.md">Українська</a> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo es un agente de terminal y una app de escritorio de código abierto que convierte los agentes de programación que ya pagas en un solo equipo.** Claude Code con tu plan de Claude, Codex con tu plan de ChatGPT, Gemini CLI, Cursor CLI, GitHub Copilot CLI y 20 más, además de cualquier clave de API o un modelo local. Comparten una sola conversación: cuando un plan llega a su límite, el siguiente termina el mismo turno.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code llega al límite de su plan a mitad de una tarea. Codex continúa el mismo turno con todo el historial, los archivos y el plan.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>Pide un cambio, mira cada paso y deshaz lo que no te guste.</sub></p>

## Por qué Codo

- **Bots que trabajan solos.** Describe la tarea con tus palabras o elige uno de los ocho bots listos. El bot se ejecuta según un horario o ante un evento (archivo nuevo, webhook, correo, pull request), escribe archivos, ejecuta comandos, construye una página web y te avisa por Telegram, Discord, Slack o correo. Con límite diario de trabajo en segundo plano y horas de silencio.
- **Nunca te quedas parado por un límite.** ¿Se acabó Claude Code? El turno pasa a Codex, Gemini, tu clave de API o un modelo local, con toda la conversación.
- **Sin nuevas suscripciones.** Codo usa las herramientas oficiales de línea de comandos con tus planes actuales y no hace de proxy de tu cuenta.
- **Equipos de agentes.** Compara respuestas lado a lado, deja que un líder reparta el trabajo (cada uno en su copia de git), revisión cruzada y votación.
- **Habilidades, oficina y límites a la vista.** Casi 3000 habilidades listas, presentaciones, hojas de cálculo y carteles a partir de una descripción, y cuánto queda de tu límite.
- **Agentes siempre activos.** `codo host` los mantiene en un servidor y responden por Telegram, Discord, Slack, WhatsApp, Signal y correo.
- **MCP, skills, memoria del proyecto (Codo.md) y `/undo` para cada cambio.**
- **También 100 % local:** Ollama, LM Studio, vLLM o cualquier endpoint `/v1`.

<a name="install"></a>
## Instalación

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

Otras opciones (Nix, paquetes .deb y .rpm, Docker, archivos únicos sin Python): [README.md](../../README.md#install)

## Inicio rápido

```bash
codo login            # elige cómo Codo habla con un modelo
cd tu-proyecto
codo                  # sesión interactiva en esta carpeta
codo ui               # la ventana de la app
codo team run "objetivo" # un equipo de agentes
```

Documentación completa (en inglés): **[README.md](../../README.md)** · Preguntas e ideas: [Discussions](https://github.com/DomaAI/Codo/discussions)

Si Codo te ahorra un límite o dos, una ⭐ ayuda a que otros desarrolladores lo encuentren.

---

Apache License 2.0. Hecho por MADD en Polonia.
