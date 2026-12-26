# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.1/codo-macos-arm64"
      sha256 "fcb51f486588a88411d875d06fd4067edbbc7faf1c65c8ad72d6d148a4780754"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.1/codo-macos-x64"
      sha256 "6dfa943b546f3ffe1dad75e6056661afcdb43caf6b62f84496dd9af7f29f891b"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.1/codo-linux-arm64"
      sha256 "740d4a477de72aeb0263c838743a0528f098549d6bb7265da9be2162bda70af9"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.1/codo-linux-x64"
      sha256 "28c4754d3da662c0a1319b6d3b2b981b8dd6eba258623df718460ccb04b33642"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.37.1/codo.1"
    sha256 "3770832a823623973bbf483b3d6fb30ad2ad3cce25e80f4c29c421e0ab8904c4"
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
    resource("manpage").stage { man1.install "codo.1" } if resources.any? { |r| r.name == "manpage" }
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
