# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.0/codo-macos-arm64"
      sha256 "37a7da731be2a745facaa3c6dd6d70c2a0ca16cb276482dc52a5ba29348a0d5f"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.0/codo-macos-x64"
      sha256 "491c67a01c4546e116f1677a6967afc98654338a98aa5e122711e1e35e8379e7"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.0/codo-linux-arm64"
      sha256 "dbb69807dc2162824ba61bbfceceb1c43f57d61d2f326b53f52e967c17bc6be4"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.0/codo-linux-x64"
      sha256 "f2163831affe70afce28882e2d0cf16086306b5b1b3116d7d3d0718dac02ccd1"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.0/codo.1"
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
