# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.7/codo-macos-arm64"
      sha256 "e00854c1a08d527ceec90b3c1b4b1ed15304ae1a5af1df5bbda0a4a8374aa39c"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.7/codo-macos-x64"
      sha256 "4dcfaeec456f9601514d9efef05af2f55be54a5d0587ab3fbd8417c550e6ca38"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.7/codo-linux-arm64"
      sha256 "6b35f256e42dd02fa3e935988e5843e31384012320268f304fd3afe8ddea8330"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.32.7/codo-linux-x64"
      sha256 "a5a3778078ef4160118c9d19437e21b1e1bbfce6ed1461ed04679d54f0b67aa5"
    end
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
