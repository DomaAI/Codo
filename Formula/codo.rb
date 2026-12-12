# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.5/codo-macos-arm64"
      sha256 "d1ddc5ce4808fd95b38f135fb5e3f2ef850a3022a0c36e99db3c39f16bcdbf8a"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.5/codo-macos-x64"
      sha256 "ea0dd7eec3a921e2b7912f2506736dd2f273878fbe7703e78a8c554b86532485"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.5/codo-linux-arm64"
      sha256 "e2531043400c1a68269c6e657bd2535591151d8130adee24e1fb8a5549725105"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.5/codo-linux-x64"
      sha256 "2479c78e67cf9787ec0a85ef178a3c94fedbf2336cb1bd579f1a5fdcabc14a0f"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.5/codo.1"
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
