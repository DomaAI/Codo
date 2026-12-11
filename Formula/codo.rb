# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.3/codo-macos-arm64"
      sha256 "eecfa21b4fc5faca0a41ed8ebde214722eb9cd9719b431ef44de5ba54bde224e"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.3/codo-macos-x64"
      sha256 "6269e5d7c290863bf96aedac8d833bbdf12fe717ab70520ddb3e3611215878a4"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.3/codo-linux-arm64"
      sha256 "c6becdce2cac2ddf9849b837dad2c5844cb05fa3322d3fbe2cc0781a910ab1ae"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.3/codo-linux-x64"
      sha256 "a03311357fd5d04e4fabfdd22562ee5f1569fc3ad54ea10f52ba8659a55b427f"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.3/codo.1"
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
