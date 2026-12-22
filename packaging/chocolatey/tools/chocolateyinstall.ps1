$ErrorActionPreference = 'Stop'
# Kept up to date by .github/ci/update-packages.sh on every release.
$version  = '0.36.5'
$checksum = '4c8d5d91d57204a40257e4b9361399d2641d443490263772408ea222451dc30b'
$toolsDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

# The single file codo.exe; Chocolatey adds a shim for it, so 'codo' works in any new terminal.
Get-ChocolateyWebFile -PackageName $env:ChocolateyPackageName `
  -FileFullPath (Join-Path $toolsDir 'codo.exe') `
  -Url64bit "https://github.com/DomaAI/Codo/releases/download/v$version/codo-windows-x64.exe" `
  -Checksum64 $checksum -ChecksumType64 'sha256'
