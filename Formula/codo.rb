# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.4/codo-macos-arm64"
      sha256 "317d51d84f793a0eecbdd1bb0220ced6b3bf7262d4c206eccf46f681e935d1d4"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.4/codo-macos-x64"
      sha256 "f909f382e90e476cee117da8577c341d00cc0c23769506a4d011587cbe419b64"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.4/codo-linux-arm64"
      sha256 "91607096b01812be9c207faf9f4e024238a4ef8803723411c1abf26b41e9f144"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.4/codo-linux-x64"
      sha256 "dd25d7414f154ef3d030620538d8242de142dbfea810cf7ac9e77f93c54e68c3"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.36.4/codo.1"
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
