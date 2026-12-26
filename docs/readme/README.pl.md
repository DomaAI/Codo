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
  <a href="README.it.md">Italiano</a> ·
  <a href="README.tr.md">Türkçe</a> ·
  <a href="README.uk.md">Українська</a> ·
  <b>Polski</b>
</p>

**Codo to otwarty agent w terminalu i aplikacja na komputer, która z agentów do programowania, za które już płacisz, robi jeden zespół.** Claude Code na Twoim planie Claude, Codex na planie ChatGPT, Gemini CLI, Cursor CLI, GitHub Copilot CLI i 20 innych, do tego dowolny klucz API albo model lokalny. Wszystkie mają jedną rozmowę: gdy jeden plan skończy limit, kolejny mózg kończy tę samą turę.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code w połowie zadania dochodzi do limitu planu. Codex przejmuje tę samą turę z całą historią, plikami i planem.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>Zlecasz zmianę, widzisz każdy krok i każdą edycję, a co Ci nie pasuje, cofasz.</sub></p>

## Dlaczego Codo

- **Boty, które pracują same.** Opisz zadanie własnymi słowami albo weź jednego z ośmiu gotowych botów. Bot działa o porze albo na zdarzenie (nowy plik, webhook, poczta, pull request), pisze pliki, uruchamia polecenia, zbuduje stronę i odpisze Ci na Telegramie, Discordzie, Slacku albo mailem. Dzienny limit pracy w tle i godziny ciszy.
- **Limit już nie zatrzymuje pracy.** Skończył się Claude Code? Tura idzie dalej na Codexie, Gemini, Twoim kluczu API albo modelu lokalnym, z całą rozmową.
- **Bez nowej subskrypcji.** Codo używa oficjalnych narzędzi wiersza poleceń na Twoich planach i nie pośredniczy w Twoim koncie.
- **Zespoły agentów.** Odpowiedzi obok siebie, prowadzący dzieli pracę (każdy w swojej kopii git), wzajemna recenzja i głosowanie.
- **Umiejętności, Biuro i limity na widoku.** Prawie 3000 gotowych umiejętności, prezentacje, arkusze i plakaty z jednego opisu oraz informacja, ile zostało z limitu.
- **Agenci zawsze w pracy.** `codo host` trzyma ich na serwerze, odpisują na Telegramie, Discordzie, Slacku, WhatsAppie, Signalu i mailem.
- **MCP, umiejętności, pamięć projektu (Codo.md) i `/undo` dla każdej zmiany.**
- **Także w pełni lokalnie:** Ollama, LM Studio, vLLM albo dowolny adres `/v1`. Zrobione w Polsce.

<a name="install"></a>
## Instalacja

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

Inne sposoby (Nix, paczki .deb i .rpm, Docker, pojedyncze pliki bez Pythona): [README.md](../../README.md#install)

## Szybki start

```bash
codo login            # wybierz, jak Codo łączy się z modelem SI
cd twoj-projekt
codo                  # rozmowa w tym folderze
codo ui               # okno aplikacji
codo team run "cel"   # zespół agentów
```

Pełna dokumentacja (po angielsku): **[README.md](../../README.md)** · Instrukcja krok po kroku: **[domaai.pl/pobierz-codo](https://domaai.pl/pobierz-codo.html)** · Pytania i pomysły: [Discussions](https://github.com/DomaAI/Codo/discussions)

Jeśli Codo oszczędzi Ci limit albo dwa, ⭐ pomoże innym programistom go znaleźć.

---

Apache License 2.0. Tworzy MADD w Polsce.
