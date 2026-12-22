$ErrorActionPreference = 'Stop'
# Kept up to date by .github/ci/update-packages.sh on every release.
$version  = '0.36.4'
$checksum = '087f38ec8381d85eab44b88cc50e6be1e5720bbf76341397726a90176082d17b'
$toolsDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

# The single file codo.exe; Chocolatey adds a shim for it, so 'codo' works in any new terminal.
Get-ChocolateyWebFile -PackageName $env:ChocolateyPackageName `
  -FileFullPath (Join-Path $toolsDir 'codo.exe') `
  -Url64bit "https://github.com/DomaAI/Codo/releases/download/v$version/codo-windows-x64.exe" `
  -Checksum64 $checksum -ChecksumType64 'sha256'
