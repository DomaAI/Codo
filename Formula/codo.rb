# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.38.0/codo-macos-arm64"
      sha256 "4c2c3980fc897634e4880b5d4ee2167f75e31e52630e59bbf4eca07b020288a1"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.38.0/codo-macos-x64"
      sha256 "edc3a09901ce363019056f860e0f6ac05dfce6ec120ca9550c5aec27f37e556e"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.38.0/codo-linux-arm64"
      sha256 "ccb0416991567791a3bef3f537eccc57a59bbd505d5cb698c6065d0c9465baff"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.38.0/codo-linux-x64"
      sha256 "d0c82cd6d4fbc7637397c5c7009cf40bc2a5a44f5c2e507cae70e8a5141d9905"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.38.0/codo.1"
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
