$target = Join-Path $HOME ".claude\skills\optimizing-prompts"
if (Test-Path $target) {
    Remove-Item -Recurse -Force $target
}
Copy-Item -Recurse (Join-Path $PSScriptRoot "..\optimizing-prompts") $target
Write-Output $target
