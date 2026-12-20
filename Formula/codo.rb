# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.10/codo-macos-arm64"
      sha256 "4ba96052c42d22c5b66b6d0f13c6fe56ea5363324a805155e14d70a1c6debb7b"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.10/codo-macos-x64"
      sha256 "b727ebde718e4e8cf41449bb00639406c87f5b71760a2d6806481087823656d0"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.10/codo-linux-arm64"
      sha256 "db01354c19a22fb3396dd02c257923571fda8ae391e0a5d76da8c36872e1a5d0"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.10/codo-linux-x64"
      sha256 "d9d9ab1c03ba4649d9edaeab4d5c3e10bc8af22fc2d1f5fe607011bafa4194e8"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.10/codo.1"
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
