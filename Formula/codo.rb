# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.3/codo-macos-arm64"
      sha256 "075393fc2407a0adc162cf4df99a30948ff0496f0f81310598d2d0b2f923f041"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.3/codo-macos-x64"
      sha256 "5ed22cbb5bdebc85ee60c28418cc2e016ea8fcbdd1c91de678829487617361b5"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.3/codo-linux-arm64"
      sha256 "88fab95cf4b2cae95d13c88f9fb4acc9113401ebc75fa5292f972e4312944223"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.3/codo-linux-x64"
      sha256 "49bdc9ebd036abfc748ae120924ea3ff313a1117b67c13612c2fc9d5160b9efd"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.39.3/codo.1"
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
