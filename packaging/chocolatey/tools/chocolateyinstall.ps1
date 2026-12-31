$ErrorActionPreference = 'Stop'
# Kept up to date by .github/ci/update-packages.sh on every release.
$version  = '0.39.3'
$checksum = '8f705f0306fcd717e626e66c19c1c378a7d762836d7b6bdf1ede4bb3f0e1fd16'
$toolsDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

# The single file codo.exe; Chocolatey adds a shim for it, so 'codo' works in any new terminal.
Get-ChocolateyWebFile -PackageName $env:ChocolateyPackageName `
  -FileFullPath (Join-Path $toolsDir 'codo.exe') `
  -Url64bit "https://github.com/DomaAI/Codo/releases/download/v$version/codo-windows-x64.exe" `
  -Checksum64 $checksum -ChecksumType64 'sha256'
