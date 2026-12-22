# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.5/codo-macos-arm64"
      sha256 "3b9f7fe94e1517540361ed795d0cfa0640276a40aee33ec616a6b5d4d75d6b79"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.5/codo-macos-x64"
      sha256 "968d79363b9d2ca04e830084d07d13d8045848850582ae51c487b508b08838d7"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.5/codo-linux-arm64"
      sha256 "53bef83fe0e6c224d70f5293e3c4cf43b7e03b1f720a3a1b10b4489f66cc945e"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.5/codo-linux-x64"
      sha256 "fb8ecee392e586361c193fec111f3bfd932e66c070a0bc11cdb62bbf47d55106"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.36.5/codo.1"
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
