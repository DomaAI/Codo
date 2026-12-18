# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.9/codo-macos-arm64"
      sha256 "0188f90a7cd6b5d607474b52372f4cb16340ead875ba5763b478226621c0cba6"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.9/codo-macos-x64"
      sha256 "07ec910904cf520f6040c056273ecf601193e232739928672c7766cf874d2cb2"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.9/codo-linux-arm64"
      sha256 "def39b6c112ec971227abf3a063a8888ee16baa3dc8879be6df54ea2b6458682"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.9/codo-linux-x64"
      sha256 "18c93ac526adec46f18d307d3d2074c2bf1beaa9a0a9ddaeeb1725882fff50a5"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.9/codo.1"
    sha256 "afef1f9d8f50939c5cdbbeafd650c25c169a3c6c6060c551dfa062365b3ae59b"
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
    resource("manpage").stage { man1.install "codo.1" } if resources.any? { |r| r.name == "manpage" }
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
