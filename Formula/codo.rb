# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.0/codo-macos-arm64"
      sha256 "8d4615f606df42df9ac6c5778bf236d4b4c51ede399114d9747d4c8127be8296"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.0/codo-macos-x64"
      sha256 "7c3672a937f509a47f0dbc0c952028f325741c6cebc29c623c6974e2ac113e74"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.0/codo-linux-arm64"
      sha256 "aa402518fe7ecbf2eb86bc7fb58162642cbbec95e4600344e108ef131744b779"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.0/codo-linux-x64"
      sha256 "6b8743be41ae8d9de822a4bfc0f455965d66f2fdc4070e0802bbc44d9bd8e22e"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.36.0/codo.1"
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
