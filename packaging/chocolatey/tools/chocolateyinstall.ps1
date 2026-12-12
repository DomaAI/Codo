$ErrorActionPreference = 'Stop'
# Kept up to date by .github/ci/update-packages.sh on every release.
$version  = '0.35.5'
$checksum = 'da055b92da96ca5c275fbc06944d486d8b766e1f93a9c89df4b455f5cc31d8b8'
$toolsDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

# The single file codo.exe; Chocolatey adds a shim for it, so 'codo' works in any new terminal.
Get-ChocolateyWebFile -PackageName $env:ChocolateyPackageName `
  -FileFullPath (Join-Path $toolsDir 'codo.exe') `
  -Url64bit "https://github.com/DomaAI/Codo/releases/download/v$version/codo-windows-x64.exe" `
  -Checksum64 $checksum -ChecksumType64 'sha256'
