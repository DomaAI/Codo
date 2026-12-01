# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.8/codo-macos-arm64"
      sha256 "ea4831a2ae2790575b0c54166b323378f5e09e211a68ad25fd9f08e94c74e5d8"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.8/codo-macos-x64"
      sha256 "0fdb7f91352e870630febb8f18273de0bf5b005683f504c2e7533bf61a0ef075"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.8/codo-linux-arm64"
      sha256 "89935b4236507ca22058d275fd297eef6221495c4ababe324478bd2889f445cc"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.8/codo-linux-x64"
      sha256 "574607a8bfe3bc56b7713d3f988bb40ba628a5157e7532de0bc502a0bd1da891"
    end
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
