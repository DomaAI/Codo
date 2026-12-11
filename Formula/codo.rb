# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.1/codo-macos-arm64"
      sha256 "30aebb143fa9baeb053dc81f1a9a2e060b67dc2778f1d07a1cf401e59ec96984"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.1/codo-macos-x64"
      sha256 "dcbc3c359dd6f1c8761137d573a3c3d9bab55e389e7cfed4b0d6b515586164aa"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.1/codo-linux-arm64"
      sha256 "23b5e89c962a64ba09f9009b40237878b341ec9078a8cece59ba2fe4aa852881"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.1/codo-linux-x64"
      sha256 "1074f65a07cdac7b59531864dd621c235934a04a1fb97c69f0ea028ac3ad6402"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.1/codo.1"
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
