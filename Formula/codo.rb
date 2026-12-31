# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.4/codo-macos-arm64"
      sha256 "0e4492685550ae4c6c06414bd792e0f4d4b5b02277390b039bc74e26300980bb"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.4/codo-macos-x64"
      sha256 "829b3cad6ff5907e37d3170a7ab757619fa828e94549a0714eb7939e13d5a717"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.4/codo-linux-arm64"
      sha256 "57cb83acef0012d0b04ee325042cbc92ec5e79f42db1b2fcc8dd1995247dbc84"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.4/codo-linux-x64"
      sha256 "c93eb211681d1444987e1d35415c414b919247a503700b14ec9a6d5043dc6dd9"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.39.4/codo.1"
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
