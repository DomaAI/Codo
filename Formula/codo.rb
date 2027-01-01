# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.6/codo-macos-arm64"
      sha256 "ebfe30be9562d51dfdc7e8437a97142dfbb63543cf36bc0ed2631b76b5a43c24"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.6/codo-macos-x64"
      sha256 "d4887a2f384214364944af8c863a2d37e09787916be464dd2293b5d5d8dca107"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.6/codo-linux-arm64"
      sha256 "d1d84c0fc4ad1c661d6c40a5464c112e79e58db9c3288763e05d6e965e800a6b"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.6/codo-linux-x64"
      sha256 "c2f64d5851535f58ef45061876afb8e7b975573726ee5e32143893cf63344b04"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.39.6/codo.1"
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
