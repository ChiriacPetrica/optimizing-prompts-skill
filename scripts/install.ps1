$ErrorActionPreference = 'Stop'
$target = Join-Path $HOME ".claude\skills\optimizing-prompts"
if (Test-Path $target) {
    Remove-Item -Recurse -Force $target
}
New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
Copy-Item -Recurse (Join-Path $PSScriptRoot "..\optimizing-prompts") $target
Write-Output $target
