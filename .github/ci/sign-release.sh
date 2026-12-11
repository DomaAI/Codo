#!/usr/bin/env bash
# Signs a draft release on the maintainer's Mac, between release.yml (which builds the draft)
# and the push to `publish` (which takes the hashes for Homebrew, Scoop and AUR from SHA256SUMS):
#   - macOS single files: Developer ID + hardened runtime + Apple notarization
#   - Linux single files, .deb and .rpm: detached GPG signatures (*.asc), key packaging/codo-release-key.asc
#   - SHA256SUMS: rebuilt over the signed files and signed (SHA256SUMS.asc)
# Windows files are signed in release.yml (Azure Artifact Signing).
#
#   .github/ci/sign-release.sh v0.35.2
#
# Needs: the Developer ID certificate in the keychain, ~/.appstoreconnect/asc.env (notary API key),
# gpg with the release key, its passphrase in the login keychain (service codo-gpg-release).
# Do not re-run release.yml for the tag afterwards: it uploads unsigned macOS files over these.
set -euo pipefail
tag="${1:?usage: .github/ci/sign-release.sh vX.Y.Z}"
repo="${CODO_REPO:-DomaAI/Codo}"
root="$(cd "$(dirname "$0")/../.." && pwd)"
key_file="$root/packaging/codo-release-key.asc"
mac_id="${CODO_MAC_IDENTITY:-Developer ID Application: MADD Marcin Kisielinski (Y7C73KH665)}"

[ "$(gh release view "$tag" -R "$repo" --json isDraft -q .isDraft)" = true ] \
  || { echo "$tag is not a draft: sign before publishing" >&2; exit 1; }
fpr="$(gpg --with-colons --import-options show-only --import "$key_file" | awk -F: '/^fpr/{print $10; exit}')"
pass="$(security find-generic-password -s codo-gpg-release -w)"
# shellcheck disable=SC1090
source ~/.appstoreconnect/asc.env

work="$(mktemp -d)"; trap 'rm -rf "$work"' EXIT
cd "$work"
gh release download "$tag" -R "$repo" --dir .
shasum -a 256 -c --quiet SHA256SUMS

# macOS: PyInstaller unpacks its libraries at start, so library validation stays off.
cat > "$work.ent" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>com.apple.security.cs.allow-unsigned-executable-memory</key><true/>
<key>com.apple.security.cs.disable-library-validation</key><true/>
</dict></plist>
PLIST
mac_files=(codo-macos-arm64 codo-macos-x64)
for f in "${mac_files[@]}"; do
  chmod +x "$f"
  codesign --force --sign "$mac_id" --options runtime --timestamp \
    --entitlements "$work.ent" --identifier im.madd.codo "$f"
  codesign --verify --strict "$f"
done
rm -f "$work.ent"
ver="$(HOME="$(mktemp -d)" ./codo-macos-"$(uname -m | sed 's/x86_64/x64/')" version | head -1)"
echo "macOS signed: $ver"
mkdir notarize && cp "${mac_files[@]}" notarize/ && ditto -c -k notarize notarize.zip
xcrun notarytool submit notarize.zip --key "${ASC_KEY_PATH/#\~/$HOME}" --key-id "$ASC_KEY_ID" \
  --issuer "$ASC_ISSUER_ID" --wait | tee notary.log
grep -q "status: Accepted" notary.log || { echo "notarization not accepted" >&2; exit 1; }
rm -rf notarize notarize.zip notary.log

# Linux: detached signatures next to every file.
gpg_sign() { gpg --batch --yes --pinentry-mode loopback --passphrase-fd 0 --local-user "$fpr" \
  --armor --detach-sign --output "$1.asc" "$1" <<<"$pass"; }
linux_files=(codo-linux-x64 codo-linux-arm64 ./*.deb ./*.rpm)
for f in "${linux_files[@]}"; do gpg_sign "${f#./}"; done
cp "$key_file" codo-release-key.asc

rm -f SHA256SUMS SHA256SUMS.asc
files=(); for f in *; do files+=("$f"); done
shasum -a 256 "${files[@]}" > SHA256SUMS
gpg_sign SHA256SUMS
gpg --status-fd 1 --verify SHA256SUMS.asc SHA256SUMS 2>/dev/null | grep -q "^\[GNUPG:\] VALIDSIG $fpr" \
  || { echo "SHA256SUMS signature does not verify" >&2; exit 1; }

upload=("${mac_files[@]}" ./*.asc SHA256SUMS)
gh release upload "$tag" -R "$repo" --clobber "${upload[@]}"
echo "Signed $tag: ${#mac_files[@]} macOS files notarized, $(ls ./*.asc | wc -l | tr -d ' ') GPG signatures, SHA256SUMS refreshed."
