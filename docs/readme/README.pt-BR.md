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
  <b>Português (Brasil)</b> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.it.md">Italiano</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.uk.md">Українська</a> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo é um agente de terminal de código aberto e um aplicativo de desktop que reúne em uma equipe os agentes de programação que você já paga.** Claude Code com a sua assinatura do Claude, Codex com a sua assinatura do ChatGPT, Gemini CLI, Cursor CLI, GitHub Copilot CLI e mais 20, além de qualquer chave de API ou um modelo local. Todos compartilham uma única conversa: quando uma assinatura atinge o limite, o próximo modelo conclui a mesma etapa.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>O Claude Code atinge o limite no meio da tarefa. O Codex assume a mesma etapa com todo o histórico, os arquivos e o plano.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>Peça uma mudança, veja cada passo e desfaça o que não gostar.</sub></p>

## Por que Codo

- **Robôs que trabalham sozinhos.** Descreva a tarefa com suas palavras ou escolha um dos oito robôs prontos. O robô roda em um horário ou em um evento (arquivo novo, webhook, e-mail, pull request), escreve arquivos, executa comandos, monta uma página e avisa você pelo Telegram, Discord, Slack ou e-mail. Com limite diário para o trabalho em segundo plano e horários de silêncio.
- **Nunca mais preso a um limite.** O Claude Code atingiu o limite? A etapa passa para o Codex, o Gemini, sua chave de API ou um modelo local, com a conversa inteira.
- **Nenhuma assinatura nova.** O Codo usa as ferramentas oficiais de linha de comando com as assinaturas que você já tem e não encaminha sua conta por um proxy.
- **Equipes de agentes.** Compare respostas lado a lado, um líder divide o trabalho (cada um em sua própria cópia do repositório Git), revisão cruzada e votação.
- **Habilidades, escritório e limites à vista.** Quase 3.000 habilidades prontas, apresentações, planilhas e cartazes a partir de uma descrição, e quanto resta do seu limite.
- **Agentes sempre ativos.** `codo host` mantém os agentes rodando em um servidor, e eles respondem pelo Telegram, Discord, Slack, WhatsApp, Signal e e-mail.
- **MCP, habilidades (skills), memória do projeto (Codo.md) e `/undo` para cada alteração.**
- **Também totalmente local:** Ollama, LM Studio, vLLM ou qualquer endpoint `/v1`. Feito na Europa.

<a name="install"></a>
## Instalação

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

Outras formas (Nix, pacotes .deb e .rpm, Docker, arquivos únicos sem Python): [README.md](../../README.md#install)

## Primeiros passos

```bash
codo login            # escolha como o Codo fala com um modelo
cd seu-projeto
codo                  # sessão interativa nesta pasta
codo ui               # a janela do app
codo team run "objetivo" # uma equipe de agentes
```

Documentação completa (em inglês): **[README.md](../../README.md)** · Perguntas e ideias: [Discussions](https://github.com/DomaAI/Codo/discussions)

Se o Codo ajudou você a contornar um limite, uma ⭐ ajuda outros desenvolvedores a encontrá-lo.

---

Licença Apache 2.0. Feito pela MADD na Polônia.
