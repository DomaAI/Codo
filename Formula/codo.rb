# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.2/codo-macos-arm64"
      sha256 "1cac496c2aa8367f13ec7b10c17bffa4ae372fe99a20dc0079b9d2ef40ad5512"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.2/codo-macos-x64"
      sha256 "599d0ea3e02dcd6800f4311d643df80e37f0b6c2ae495d7021dea3c41a1882ab"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.2/codo-linux-arm64"
      sha256 "659f2a72c9b42360d8d724fc0248c32d49d8c0b069135ee9d7f931948f422705"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.36.2/codo-linux-x64"
      sha256 "7fd74eaeea1dea6f332cb773adf8191699ce3228494a4c50888182bd23a51046"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.36.2/codo.1"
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
