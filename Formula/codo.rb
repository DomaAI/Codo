# Homebrew formula for Codo. Kept up to date by .github/workflows/release.yml.
#   brew tap DomaAI/codo https://github.com/DomaAI/Codo && brew install codo
class Codo < Formula
  desc "Team of AI agents on the plans you already pay for: Claude Code, Codex, Gemini CLI, any API"
  homepage "https://domaai.pl/en/codo"
  license "Apache-2.0"

  on_macos do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.34.0/codo-macos-arm64"
      sha256 "5a6e76a143f23a91cefa04570b36b8db07533a9be60250dacf0ecbec15c516c8"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.34.0/codo-macos-x64"
      sha256 "b7bf1e26b94907e75c596a7cbce1f551de10ba80a4427198b8db7d8ad5c20961"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/DomaAI/Codo/releases/download/v0.34.0/codo-linux-arm64"
      sha256 "100af00afa9d9d1fd8976e1972f4464994c6468cf05278bb92c4a62a93917aa0"
    end
    on_intel do
      url "https://github.com/DomaAI/Codo/releases/download/v0.34.0/codo-linux-x64"
      sha256 "db086b297b5e0f147b415b394ef8150b294834442073e69c4a3fee63b333d16b"
    end
  end

  # release-manpage: populated when a release ships codo.1
  resource "manpage" do
    url "https://github.com/DomaAI/Codo/releases/download/v0.34.0/codo.1"
    sha256 "ab0da4f2721881aee0d86ffda81de85983ac11139b4e240d6858cbea2bdcd1d2"
  end

  def install
    bin.install Dir["codo-*"].first => "codo"
    resource("manpage").stage { man1.install "codo.1" } if resources.any? { |r| r.name == "manpage" }
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/codo --version")
  end
end
