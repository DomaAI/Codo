# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.2/codo-macos-arm64"
      sha256 "df1262f755690b737aad9a0af0d1a5a30a8f8d9e7aa67d7c27c59db9098f77d3"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.2/codo-macos-x64"
      sha256 "b4bc7f8aba588f35ce57e04c565f741b7e48067fb58e57f1dd6144d668294914"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.2/codo-linux-arm64"
      sha256 "9cd2d1f69599057e8bc3b42c06d00e93dfdd9b04a7194379ac5e014f13ddcc87"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.2/codo-linux-x64"
      sha256 "54b7bd6bebdf4caaa9521fb2ebb023940860fb43171b5362b6ad928b25d1f679"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.2/codo.1"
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
