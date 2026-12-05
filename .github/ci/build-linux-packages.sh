#!/usr/bin/env bash
# Builds .deb and .rpm packages from the Linux single files with nfpm (pinned, checked by SHA-256).
#   build-linux-packages.sh <version without v> <dir with codo-linux-x64 and/or codo-linux-arm64> <out dir>
# Writes codo_<ver>_amd64.deb, codo-<ver>-1.x86_64.rpm (and arm64/aarch64) plus stable names
# codo_amd64.deb, codo.x86_64.rpm, ... for .../releases/latest/download/.
# Set NFPM to an nfpm binary to skip the download.
set -euo pipefail
ver="$1"; bins="$2"; out="$3"
here="$(cd "$(dirname "$0")/../.." && pwd)"
NFPM_VERSION=2.48.0
if [ -z "${NFPM:-}" ]; then
  case "$(uname -m)" in
    x86_64) a=x86_64; sum=6d7f9a28b2f397934403950fcbba83f598b08d02edbe79a0815b3b4897341750 ;;
    aarch64|arm64) a=arm64; sum=a9a75213763783b7669719e505474c748c5ad7dc66591a195619deb50f85c2f4 ;;
    *) echo "no nfpm for $(uname -m)"; exit 1 ;;
  esac
  tmp="$(mktemp -d)"
  tgz="nfpm_${NFPM_VERSION}_Linux_${a}.tar.gz"
  curl -fsSL -o "$tmp/$tgz" "https://github.com/goreleaser/nfpm/releases/download/v${NFPM_VERSION}/$tgz"
  echo "$sum  $tmp/$tgz" | sha256sum -c -
  tar -xzf "$tmp/$tgz" -C "$tmp" nfpm
  NFPM="$tmp/nfpm"
fi
mkdir -p "$out"
outabs="$(cd "$out" && pwd)"
built=0
for pair in x64:amd64:x86_64 arm64:arm64:aarch64; do
  IFS=: read -r name deb rpm <<< "$pair"
  bin="$bins/codo-linux-$name"
  [ -f "$bin" ] || continue
  stage="$(mktemp -d)"
  cp "$bin" "$stage/codo"
  gzip -n -c "$here/packaging/man/codo.1" > "$stage/codo.1.gz"
  for p in deb rpm; do
    (cd "$stage" && CODO_VERSION="$ver" CODO_ARCH="$deb" \
      "$NFPM" package --config "$here/packaging/nfpm/nfpm.yaml" --packager "$p" --target "$outabs/")
  done
  rm -rf "$stage"
  [ -f "$out/codo_${ver}_${deb}.deb" ] && [ -f "$out/codo-${ver}-1.${rpm}.rpm" ] || { echo "unexpected package names:"; ls "$out"; exit 1; }
  cp "$out/codo_${ver}_${deb}.deb" "$out/codo_${deb}.deb"
  cp "$out/codo-${ver}-1.${rpm}.rpm" "$out/codo.${rpm}.rpm"
  built=$((built + 1))
done
[ "$built" -gt 0 ] || { echo "no codo-linux-* binaries in $bins"; exit 1; }
ls -la "$out"
