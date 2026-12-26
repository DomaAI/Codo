# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.2/codo-macos-arm64"
      sha256 "be0bdb0278e5d487de7cc516bba749d8a1e6e0809b8e676d3941cf772e31090a"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.2/codo-macos-x64"
      sha256 "5f316c7fbe0ff41aee48156b478ec5df47037531b37f3543e38769363d3ddd14"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.2/codo-linux-arm64"
      sha256 "bd1cb00bccde743d6d066b25fab233113b0eaeadb54e9ba4abd2d8f3963ec0ff"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.2/codo-linux-x64"
      sha256 "295b103f13a2a90db964821cc259a8366978d278aebe9c7698b319b053388a9a"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.37.2/codo.1"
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
