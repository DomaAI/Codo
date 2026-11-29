# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.6/codo-macos-arm64"
      sha256 "4f1b438de12ec59511e4934dbce60ffbb025960667e7d8bedaa55559cfad1e73"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.6/codo-macos-x64"
      sha256 "5f6feb337ffcd5605e8b4988aeadb40d38e52cf256f29434a8dc6a8720479b8b"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.6/codo-linux-arm64"
      sha256 "d73a33e08fb51cc8015e6d5123174f7f87377994c0c74da1b4f0f5facb6cb9ea"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.6/codo-linux-x64"
      sha256 "a63b11492812a8afe9b80049d3f5489e48c73e0b33942ead9c95748011c8bfe4"
    end
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
