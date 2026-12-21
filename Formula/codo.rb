# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.1/codo-macos-arm64"
      sha256 "461cc368d24a2735b72bbd0b80854f46ffa34215087c7a9b6e7c9fcf7b61e048"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.1/codo-macos-x64"
      sha256 "65f3cb34e13ccf08eb79e397a4f658979d4e849510d7e53a125fceea1535f07d"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.1/codo-linux-arm64"
      sha256 "7656fefbe487d77e68197271af37234b8ade57943ed688fc1a79919435224269"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.1/codo-linux-x64"
      sha256 "83c6c43aa3dc9938c886fccb4587381661e7af75d8ce4b6e010988672eab4af6"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.36.1/codo.1"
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
