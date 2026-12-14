# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.8/codo-macos-arm64"
      sha256 "a002a87cd448f95993b761c9ccb94218e4383a5b3c4e860567bf4f2e16a8da26"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.8/codo-macos-x64"
      sha256 "10e953e5b6d36b700bff1a5b64e66d514fea6b02af6620f89c931d883aff1250"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.8/codo-linux-arm64"
      sha256 "33f168e62dcfa1a4e7fce937866e84204cf836db9b3e9c4c0591301eeac718b8"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.35.8/codo-linux-x64"
      sha256 "6332626999f1338e206932db952f6b9dfa78222a31d3b7e2316df7360c7bc16c"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.35.8/codo.1"
    sha256 "49c373446062e6d32cc12bbb983aab113be15b4b3ec9df98749df3a7cb8d905d"
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
    resource("manpage").stage { man1.install "codo.1" } if resources.any? { |r| r.name == "manpage" }
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
