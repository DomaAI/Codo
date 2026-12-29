# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.0/codo-macos-arm64"
      sha256 "becee15c362c5ad7038ab2a7830cf21a200793c8d91d46c415c869b17e8ec165"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.0/codo-macos-x64"
      sha256 "23858713e1d69f6f5249b16dc82aef1bc5f25a6406a3a92fe1a6fd2b1144809d"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.0/codo-linux-arm64"
      sha256 "c8ba4655d3d79cfba4cf31a3a1f070ccbb87d3d303143807e10a0c236dfab6f9"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.39.0/codo-linux-x64"
      sha256 "73e5393807f4fc224461f2638ae104ce5ce272c248fb37ab3434307adf3c819e"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.39.0/codo.1"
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
