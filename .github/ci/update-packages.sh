#!/usr/bin/env bash
# Rewrites Formula/codo.rb, bucket/codo.json, the AUR codo-bin PKGBUILD + .SRCINFO and the Chocolatey package for a release.
#   update-packages.sh <version without v> <path to SHA256SUMS>
set -euo pipefail
ver="$1"; sums="$2"
sha() { awk -v f="$1" '$2 == f {print $1}' "$sums"; }
f=Formula/codo.rb
sed -i.bak -E "s/^  version \"[^\"]*\"/  version \"$ver\"/; s#/download/v[0-9][^/]*/#/download/v$ver/#g" "$f"
for n in codo-macos-arm64 codo-macos-x64 codo-linux-arm64 codo-linux-x64; do
  s="$(sha "$n")"; [ -n "$s" ] || { echo "no sum for $n"; exit 1; }
  awk -v n="$n" -v s="$s" '{ if (hit && $1 == "sha256") { sub(/"[0-9a-f]+"/, "\"" s "\""); hit=0 } if (index($0, "/" n "\"")) hit=1; print }' "$f" > "$f.tmp" && mv "$f.tmp" "$f"
done
# Old releases do not have the asset. Keep those formulae installable.
man_sha="$(sha codo.1)"
python3 - "$f" "$ver" "$man_sha" <<'PYMAN'
import re, sys
from pathlib import Path
p, version, digest = sys.argv[1:]
path = Path(p)
start = "  # release-manpage: populated when a release ships codo.1"
marker = re.escape(start) + r'(?:\n  resource "manpage" do\n.*?\n  end)?'
resource = (
    '\n  resource "manpage" do\n'
    f'    url "https://github.com/DomaAI/Codo/releases/download/v{version}/codo.1"\n'
    f'    sha256 "{digest}"\n'
    '  end'
) if digest else ""
text, count = re.subn(marker, lambda _: start + resource, path.read_text(), flags=re.S)
if count != 1:
    raise SystemExit("Homebrew manpage marker missing or duplicated")
path.write_text(text)
PYMAN
b=bucket/codo.json
w="$(sha codo-windows-x64.exe)"; [ -n "$w" ] || { echo "no sum for windows"; exit 1; }
python3 - "$b" "$ver" "$w" <<'PY'
import json, sys
p, ver, h = sys.argv[1:]
d = json.load(open(p))
d["version"] = ver
a = d["architecture"]["64bit"]
a["url"] = f"https://github.com/DomaAI/Codo/releases/download/v{ver}/codo-windows-x64.exe#/codo.exe"
a["hash"] = h
open(p, "w").write(json.dumps(d, indent=4) + "\n")
PY
rm -f "$f.bak"
# AUR codo-bin: new version, pkgrel back to 1, sums for both architectures (PKGBUILD and .SRCINFO).
x="$(sha codo-linux-x64)"; r="$(sha codo-linux-arm64)"
[ -n "$x" ] && [ -n "$r" ] || { echo "no sum for linux"; exit 1; }
python3 - packaging/aur/codo-bin "$ver" "$x" "$r" <<'PY'
import re, sys
from pathlib import Path
d, ver, x64, arm = sys.argv[1:]
subs = [(r"^(\s*pkgver\s*=\s*).*$", rf"\g<1>{ver}"), (r"^(\s*pkgrel\s*=\s*).*$", r"\g<1>1"),
        (r"(codo-linux-(?:x64|arm64)-)[0-9][^:]*::", rf"\g<1>{ver}::"), (r"/download/v[0-9][^/]*/", f"/download/v{ver}/"),
        (r"^(\s*sha256sums_x86_64\s*=\s*\(?'?)[0-9a-f]{64}", rf"\g<1>{x64}"),
        (r"^(\s*sha256sums_aarch64\s*=\s*\(?'?)[0-9a-f]{64}", rf"\g<1>{arm}")]
for name in ("PKGBUILD", ".SRCINFO"):
    f = Path(d) / name
    t = f.read_text()
    for a, b in subs:
        t = re.sub(a, b, t, flags=re.M)
    f.write_text(t)
PY
# Chocolatey: version in the nuspec, version and checksum of codo-windows-x64.exe in the install script.
python3 - packaging/chocolatey "$ver" "$w" <<'PY'
import re, sys
from pathlib import Path
d, ver, h = sys.argv[1:]
n = Path(d) / "codo.nuspec"
n.write_text(re.sub(r"<version>[^<]*</version>", f"<version>{ver}</version>", n.read_text(), count=1))
i = Path(d) / "tools" / "chocolateyinstall.ps1"
t = re.sub(r"^\$version\s*=\s*'[^']*'", f"$version  = '{ver}'", i.read_text(), flags=re.M)
t = re.sub(r"^\$checksum\s*=\s*'[0-9a-f]{64}'", f"$checksum = '{h}'", t, flags=re.M)
i.write_text(t)
PY
