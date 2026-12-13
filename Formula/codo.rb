# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.6/codo-macos-arm64"
      sha256 "67545cbd9ca200aedd870fa9e9edcf15effd1809bd8f638fad28a1c7826d0734"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.6/codo-macos-x64"
      sha256 "3486458875c26e3036346dce7f92a21e709c2c921cb8eacd9073a9e9c065750f"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.6/codo-linux-arm64"
      sha256 "8f322332940a5e288f0b3d8ecf335c7eddb82d58bc4978352fc60adf91babf6c"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.6/codo-linux-x64"
      sha256 "5005ea68793138d06e284d9c0fd41181599cd5871e4f2edab3439b2191daee80"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.6/codo.1"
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
