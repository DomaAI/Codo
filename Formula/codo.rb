# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.33.1/codo-macos-arm64"
      sha256 "720ac9cc3593bf5b6a58cafd6839cdd5c5b49007fd03208b7b3d6ce5731aa0c9"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.33.1/codo-macos-x64"
      sha256 "38fe76c5cb9ca11059282d0dd059d45ec9e547880bfb56084f9836f94ef72487"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.33.1/codo-linux-arm64"
      sha256 "d40a6454d6cf5b7c1d6dab4e22a6499943969fc10d8e455667e8dac441d2db1d"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.33.1/codo-linux-x64"
      sha256 "56955a92da566d6d1813be6e36a06db0a837629566507e871cfd57b810bef738"
    end
  end

  # release-manpage: populated when a release ships codo.1

  def install
    bin.install Dir["codo-*"].first => "codo"
    resource("manpage").stage { man1.install "codo.1" } if resources.any? { |r| r.name == "manpage" }
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
