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
  <b>Türkçe</b> ·
  <a href="README.uk.md">Українська</a> ·
  <a href="README.pl.md">Polski</a>
</p>

**Codo, zaten ödediğiniz kodlama ajanlarını tek bir ekipte birleştiren açık kaynaklı bir terminal ajanı ve masaüstü uygulamasıdır.** Claude aboneliğinizle Claude Code, ChatGPT aboneliğinizle Codex, Gemini CLI, Cursor CLI, GitHub Copilot CLI ve 20 tane daha, ayrıca herhangi bir API anahtarı veya yerel bir model. Hepsi tek bir konuşmayı paylaşır: bir abonelik sınırına ulaştığında sıradaki model aynı adımı tamamlar.

<p align="center">
  <img src="../../assets/demo/many-brains.webp" width="900" alt="Claude Code → Codex">
</p>
<p align="center"><sub>Claude Code görevin ortasında sınırına ulaşır. Codex aynı adımı tüm geçmiş, dosyalar ve planla birlikte devralır.</sub></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/screens/app-task-dark.webp">
    <img src="../../assets/screens/app-task.webp" width="900" alt="Codo">
  </picture>
</p>
<p align="center"><sub>Bir değişiklik iste, her adımı gör, beğenmediğini geri al.</sub></p>

## Neden Codo

- **Kendi başına çalışan botlar.** Görevi kendi sözlerinizle anlatın ya da hazır sekiz bottan birini seçin. Bot bir zamanlamaya göre veya bir olayda (yeni dosya, webhook, e-posta, pull request) çalışır, dosya yazar, komut çalıştırır, bir web sayfası oluşturur ve size Telegram, Discord, Slack ya da e-posta ile rapor verir. Arka plan işleri için günlük sınır ve sessiz saatlerle.
- **Artık sınıra takılmak yok.** Claude Code bitti mi? Adım, tüm konuşmayla birlikte Codex'e, Gemini'ye, kendi API anahtarınıza veya yerel bir modele geçer.
- **Yeni abonelik yok.** Codo resmi komut satırı araçlarını mevcut aboneliklerinizle kullanır ve hesabınızı bir proxy üzerinden geçirmez.
- **Ajan ekipleri.** Yanıtları yan yana karşılaştırın; bir lider işi böler (her biri kendi git kopyasında), çapraz inceleme, oylama.
- **Beceriler, ofis ve görünür limitler.** 3000’e yakın hazır beceri, tek bir açıklamadan sunum, tablo ve afiş, ayrıca limitinden ne kadar kaldığı.
- **Her zaman açık ajanlar.** `codo host` onları bir sunucuda çalışır tutar; Telegram, Discord, Slack, WhatsApp, Signal ve e-posta üzerinden yanıt verirler.
- **MCP, beceriler, proje belleği (Codo.md) ve her değişiklik için `/undo`.**
- **Tamamen yerel de çalışır:** Ollama, LM Studio, vLLM veya herhangi bir `/v1` uç noktası. Avrupa'da geliştirildi.

<a name="install"></a>
## Kurulum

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

Diğer yollar (Nix, .deb ve .rpm paketleri, Docker, Python gerektirmeyen tek dosyalar): [README.md](../../README.md#install)

## Hızlı başlangıç

```bash
codo login            # Codo'nun bir modelle nasıl konuşacağını seçin
cd projem
codo                  # bu klasörde etkileşimli oturum
codo ui               # uygulama penceresi
codo team run "hedef" # bir ajan ekibi
```

Tam belgeler (İngilizce): **[README.md](../../README.md)** · Sorular ve fikirler: [Discussions](https://github.com/DomaAI/Codo/discussions)

Codo sizi bir sınırdan kurtardıysa, bir ⭐ diğer geliştiricilerin onu bulmasına yardım eder.

---

Apache License 2.0. Polonya'da MADD tarafından geliştirildi.
