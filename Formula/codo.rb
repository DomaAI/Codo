# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.5/codo-macos-arm64"
      sha256 "ec6ae381944e815ace5b808fea0a8385ab7693605b7525150295cf69d6ca401b"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.5/codo-macos-x64"
      sha256 "f884241f1d35dfb0335995cb7b855ba6af1324cbec372535513e0214c76198c8"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.5/codo-linux-arm64"
      sha256 "cae55dbeaeb7028a0fc5d49506f7a24f0a812ab021a0a683cebc22ef154fbfb3"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.5/codo-linux-x64"
      sha256 "6ca14afeec291d331abd20557fb804a07c0651d07e502eb0054f58fcfaacc325"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.39.5/codo.1"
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
