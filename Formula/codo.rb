# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.3/codo-macos-arm64"
      sha256 "31aa72c92ec02796d6bfb46667131f0142565bf1b6c596be2ae2020c0ac599c8"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.3/codo-macos-x64"
      sha256 "424ddfdb0cebf372b1028bef318bafbcb880db3ba70d4aa94fce1b72b4cd7600"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.3/codo-linux-arm64"
      sha256 "4c1d7068f042bb74ab8c7c20995a4f447d6b9e9a26dac03bd8363b7895d04957"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.3/codo-linux-x64"
      sha256 "e0fb477f66176e7045604c97362e187ab3cc0c7c627cf37dad502af026243ae3"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.36.3/codo.1"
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
