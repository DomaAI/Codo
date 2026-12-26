# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.0/codo-macos-arm64"
      sha256 "1c7db1e567ef7971dd436ea9f730e9c8485d5738cf289253232e1fd10b0081cb"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.0/codo-macos-x64"
      sha256 "aba0f7f5f2f57bbd43d6d815718333e5a973f590abbb8b4130cfbb92e8a08095"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.0/codo-linux-arm64"
      sha256 "07ba7460ba3fc3b9d872a2cff5a8a385083a85165570fa556a2499d5c92b145c"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.37.0/codo-linux-x64"
      sha256 "dd29295d8c632f87159e77ee988a5af0d971ba350ab9b53abc83fa65294014bf"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.37.0/codo.1"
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
