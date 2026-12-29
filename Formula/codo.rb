# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.38.2/codo-macos-arm64"
      sha256 "5674c32bd04ce0b9e5fbefd4c92a6003d2a816a6f58672e6751c1ec0be50ffcf"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.38.2/codo-macos-x64"
      sha256 "a236f2d82f1985b403b0ccec3a0a00e367a1a69057ee92bb217f4f0cd8e66a52"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.38.2/codo-linux-arm64"
      sha256 "2584e9fd1fd5035a0da7f2ae0dee8621a30a7fece3662eda7194d8e8d4504e20"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.38.2/codo-linux-x64"
      sha256 "25712671580cdf1be4c94fe2455a5fdbc4cfce7ccd254562a9bf6998cc4b40e1"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.38.2/codo.1"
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
