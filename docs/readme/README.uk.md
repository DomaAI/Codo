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
  <b>Українська</b> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo — це термінальний агент з відкритим кодом і застосунок для комп'ютера, що об'єднує в одну команду агентів для програмування, за яких ви вже платите.** Claude Code з вашою підпискою Claude, Codex з вашою підпискою ChatGPT, Gemini CLI, Cursor CLI, GitHub Copilot CLI і ще 20, а також будь-який ключ API або локальна модель. Усі вони ведуть одну спільну розмову: коли одна підписка вичерпує ліміт, наступна модель завершує той самий крок.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code вичерпує ліміт посеред завдання. Codex продовжує той самий крок з усією історією, файлами та планом.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>Замовте зміну, дивіться кожен крок і скасуйте те, що не підходить.</sub></p>

## Чому Codo

- **Боти, які працюють самі.** Опишіть завдання своїми словами або виберіть одного з восьми готових ботів. Бот запускається за розкладом або на подію (новий файл, вебхук, лист, pull request), пише файли, виконує команди, створює вебсторінку й звітує вам у Telegram, Discord, Slack або поштою. З денним лімітом на фонову роботу й тихими годинами.
- **Більше жодних зупинок через ліміт.** Claude Code вичерпано? Крок переходить до Codex, Gemini, вашого ключа API або локальної моделі разом з усією розмовою.
- **Жодної нової підписки.** Codo використовує офіційні інструменти командного рядка з вашими наявними підписками й не пропускає ваш обліковий запис через проксі.
- **Команди агентів.** Порівнюйте відповіді поруч, керівник розподіляє роботу (кожен у власній копії git), взаємне рецензування, голосування.
- **Навички, офіс і ліміти на видноті.** Майже 3000 готових навичок, презентації, таблиці й плакати з одного опису, а також скільки лишилося від ліміту.
- **Агенти, що працюють постійно.** `codo host` тримає їх запущеними на сервері, і вони відповідають у Telegram, Discord, Slack, WhatsApp, Signal і поштою.
- **MCP, навички, пам'ять проєкту (Codo.md) і `/undo` для кожної зміни.**
- **Також повністю локально:** Ollama, LM Studio, vLLM або будь-який ендпоінт `/v1`. Створено в Європі.

<a name="install"></a>
## Встановлення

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

Інші способи (Nix, пакети .deb і .rpm, Docker, окремі файли без Python): [README.md](../../README.md#install)

## Швидкий старт

```bash
codo login            # оберіть, як Codo спілкується з моделлю
cd my-project
codo                  # інтерактивна сесія в цій теці
codo ui               # вікно застосунку
codo team run "мета"  # команда агентів
```

Повна документація (англійською): **[README.md](../../README.md)** · Питання та ідеї: [Discussions](https://github.com/DomaAI/Codo/discussions)

Якщо Codo врятував вас від ліміту, ⭐ допоможе іншим розробникам його знайти.

---

Apache License 2.0. Створено MADD у Польщі.
