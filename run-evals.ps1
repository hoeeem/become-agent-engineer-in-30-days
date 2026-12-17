# One-step eval runner for Windows.
# Start it: right-click this file > "Run with PowerShell"
# It asks for your API key without showing it, never saves it, and writes the results to results.txt.

Set-Location -Path $PSScriptRoot

$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { Write-Host "You need Python 3.11 or newer. Install it from https://www.python.org/downloads/ (tick 'Add python.exe to PATH') then run this again."; Read-Host "Press Enter to close"; exit 1 }
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)"
if ($LASTEXITCODE -ne 0) { Write-Host "Your Python is older than 3.11. Install the latest from https://www.python.org/downloads/"; Read-Host "Press Enter to close"; exit 1 }

Write-Host "1/4 Setting up (first time takes a minute)..."
if (-not (Test-Path .venv)) { python -m venv .venv }
& .\.venv\Scripts\python.exe -m pip install -q -r requirements.txt
if ($LASTEXITCODE -ne 0) { Write-Host "Install failed. Copy the error above into the chat."; Read-Host "Press Enter to close"; exit 1 }

Write-Host "2/4 Running the 17 free lock tests..."
& .\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
if ($LASTEXITCODE -ne 0) { Write-Host "Lock tests failed. Copy the output above into the chat."; Read-Host "Press Enter to close"; exit 1 }

Write-Host ""
Write-Host "3/4 Paste your Claude API key and press Enter. (It shows as dots and isn't saved anywhere.)"
$secure = Read-Host -AsSecureString
$env:ANTHROPIC_API_KEY = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure))
if (-not $env:ANTHROPIC_API_KEY) { Write-Host "No key entered. Stopping."; Read-Host "Press Enter to close"; exit 1 }

Write-Host "4/4 Running the 3 evals (a few minutes)..."
$model = if ($env:AGENT_MODEL) { $env:AGENT_MODEL } else { "claude-sonnet-5-5" }
$out = @("Eval results, $(Get-Date -Format 'dd MMM yyyy HH:mm'), model: $model")
foreach ($a in "extractor","support","research") {
  $out += ""; $out += "=== $a ==="
  $out += (& .\.venv\Scripts\python.exe -m "agents.$a.run_evals" 2>&1 | Out-String)
}
$out | Tee-Object -FilePath results.txt
Remove-Item Env:\ANTHROPIC_API_KEY

Write-Host ""
Write-Host "Done. Your results are in results.txt in this folder. Open it, copy everything, and paste it into the chat."
Read-Host "Press Enter to close"
