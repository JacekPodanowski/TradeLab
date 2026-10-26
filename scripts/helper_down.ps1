# Stops the TradeLab helper on this PC and then its load sampler (docs/VPS.md, The PC helps).
# Run by hand. The helper gets its stop_grace_period (60 s) to hand its tasks back, so the sampler stops only after that.
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot

Set-Location $Root
docker compose --profile helper stop helper
if ($LASTEXITCODE -ne 0) { throw 'docker compose stop failed; pc_load.py left running.' }

Get-CimInstance Win32_Process -Filter "Name='pythonw.exe'" |
    Where-Object { $_.CommandLine -like '*pc_load.py*' } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
Write-Output 'Helper stopped; pc_load.py stopped.'
