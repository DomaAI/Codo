$ErrorActionPreference = 'Stop'
# Kept up to date by .github/ci/update-packages.sh on every release.
$version  = '0.33.1'
$checksum = '1f266d9a46700c46029cf0b4b38c17606e12966153d6ebda872871bc9e38e837'
$toolsDir = Split-Path -Parent $MyInvocation.MyCommand.Definition

# The single file codo.exe; Chocolatey adds a shim for it, so 'codo' works in any new terminal.
Get-ChocolateyWebFile -PackageName $env:ChocolateyPackageName `
  -FileFullPath (Join-Path $toolsDir 'codo.exe') `
  -Url64bit "https://github.com/DomaAI/Codo/releases/download/v$version/codo-windows-x64.exe" `
  -Checksum64 $checksum -ChecksumType64 'sha256'
