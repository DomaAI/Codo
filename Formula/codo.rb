# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.9/codo-macos-arm64"
      sha256 "0ed64f70ab765b075217c51f9781fb8c8097116e673aa77b0c93e378d4ac2b20"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.9/codo-macos-x64"
      sha256 "563919d997110e31e5d0ad7e60b03a2c4c8a8f8c6809fda57a87718207fc1860"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.9/codo-linux-arm64"
      sha256 "8ec9faf8919d72a6015e807813b2335cf9a51fbf8bea1603a8f0f37e6f0856e1"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.9/codo-linux-x64"
      sha256 "18854775d41883bf838970d297910df5c233d574f2086bd8942e888dcae5c5dd"
    end
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
