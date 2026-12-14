[CmdletBinding()]
param(
    [string]$Target = (Join-Path $HOME ".claude\skills\optimizing-prompts")
)
$ErrorActionPreference = 'Stop'
if (Test-Path $Target) {
    Remove-Item -Recurse -Force $Target
}
New-Item -ItemType Directory -Force (Split-Path $Target) | Out-Null
Copy-Item -Recurse (Join-Path $PSScriptRoot "..\optimizing-prompts") $Target
# Running the tests leaves bytecode in the source folder; it does not belong in the skill.
Get-ChildItem $Target -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force
Write-Output $Target
