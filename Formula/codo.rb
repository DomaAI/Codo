# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.33.0/codo-macos-arm64"
      sha256 "127d5500e8c0a72b659bba7caf0baf027f35d8cee434a94035e305aba02c3bc9"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.33.0/codo-macos-x64"
      sha256 "46127bcc3a1994436b982f369a447dc42f8b2efd8d133355b64696de0a3ede86"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.33.0/codo-linux-arm64"
      sha256 "6250555784f174321f4cf7cac1a85aa2c79a542824d35ee8a65e4a4eb4c9010b"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.33.0/codo-linux-x64"
      sha256 "b6733ecf071bae0780d74eecf76c138ea7ca569dbf71e0e1a738ada1f0551e1b"
    end
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
