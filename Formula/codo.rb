# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.34.1/codo-macos-arm64"
      sha256 "b27d192c1f6e88651c685af63be84a708f263d173658e6d52ca58a8a860bf2d4"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.34.1/codo-macos-x64"
      sha256 "741759cce729c4d60ce359ba7341e1768190a9746df82cb2c2bda787e345f50b"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.34.1/codo-linux-arm64"
      sha256 "351e76dcf375de27861063ec0eef0a98b6efe812dc7b146be20e87c153991047"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.34.1/codo-linux-x64"
      sha256 "f3d88361eea0046d511e18833d6bdea0e1d1e03b0f309ff78683b1cadcb3d35c"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.34.1/codo.1"
    sha256 "398b300b99f2c274a0c6730a1d257c9a7e5edca349b4d7b57d700ce1812c1bf6"
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
    resource("manpage").stage { man1.install "codo.1" } if resources.any? { |r| r.name == "manpage" }
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
