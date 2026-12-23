# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.8/codo-macos-arm64"
      sha256 "c58e72f5faa3ede2232a82ceb9c96653e9dd024540db999534d6a129c963ccad"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.8/codo-macos-x64"
      sha256 "0307684c9ba91d58442def0f3d261a6a14e9024aee167a55844c42265b7ecb50"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.8/codo-linux-arm64"
      sha256 "ae26d0a98bfd33f61c4a1a8555eb455d713b8cb17d9f842cfcfeac6710fb5062"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.8/codo-linux-x64"
      sha256 "87e8f8c451302cc1d3cf9025cbb8bea1a417c0ec6ef469019e684bd3ecdc862f"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.36.8/codo.1"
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
