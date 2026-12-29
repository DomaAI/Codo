# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.1/codo-macos-arm64"
      sha256 "99cd722a82e70bcf6d2be48316817750a288d52386a3cc5874d6afb6a7aca81c"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.1/codo-macos-x64"
      sha256 "11a81ca4adc8ae1c1f7b2d1f61f95442bbde56765c48e5990712c6a37a711d61"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.1/codo-linux-arm64"
      sha256 "0218b550f42c63cab95eb126a7f9ebe0d0d38f08e196f8391c3e7bdca795026c"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.1/codo-linux-x64"
      sha256 "7c1bb23090d6c40572083606280dd80af9a3232c2dd543f045a4dc23fe1181ed"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.39.1/codo.1"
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
