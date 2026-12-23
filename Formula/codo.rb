# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.9/codo-macos-arm64"
      sha256 "77015a27fc5c648eeb6bd345b0ce331427b17ba7912098d20fc7f766f6b26944"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.9/codo-macos-x64"
      sha256 "e60588932351d315c1fb755304a7f2d90b8c35c1346856f6dfc2bb461a1860e0"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.9/codo-linux-arm64"
      sha256 "376e74cf683a6374220db4e2fc579d1d613e8fa9451c22e9a290127ee81da9c0"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.9/codo-linux-x64"
      sha256 "b4cec9a37d5f6eb9bb129cfe372c811191ce0ffac0c399a3687fa89478d9015f"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.36.9/codo.1"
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
