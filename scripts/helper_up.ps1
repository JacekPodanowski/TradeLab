# Starts the TradeLab helper on this PC, with its load sampler (docs/VPS.md, The PC helps).
# Run by hand. Nothing starts it at logon, and the helper container has restart: no, so Docker won't start it alone.
# The sampler starts first: the helper stops itself when no fresh data/helper/load.json exists.
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$Python = Join-Path $Root '.venv\Scripts\pythonw.exe'
$Sampler = Join-Path $Root 'scripts\pc_load.py'
$LoadFile = Join-Path $Root 'data\helper\load.json'

function Get-Sampler {
    @(Get-CimInstance Win32_Process -Filter "Name='pythonw.exe'" | Where-Object { $_.CommandLine -like '*pc_load.py*' })
}

function Stop-Sampler {
    Get-Sampler | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
}

Set-Location $Root
try {
    if ((Get-Sampler).Count -eq 0) {
        Start-Process -FilePath $Python -ArgumentList "`"$Sampler`"" -WorkingDirectory $Root -WindowStyle Hidden
        Write-Output 'pc_load.py started.'
    } else {
        Write-Output 'pc_load.py was already running.'
    }

    # pc_load.py writes data/helper/load.json every 2 s: wait for it before the helper starts
    $fresh = $false
    for ($i = 0; $i -lt 20 -and -not $fresh; $i++) {
        Start-Sleep -Seconds 1
        $fresh = (Test-Path $LoadFile) -and (((Get-Date) - (Get-Item $LoadFile).LastWriteTime).TotalSeconds -lt 10)
    }
    if (-not $fresh) { throw 'pc_load.py did not write data\helper\load.json in 20 s; the helper is not started.' }

    docker compose --profile helper up -d --build helper
    if ($LASTEXITCODE -ne 0) { throw 'docker compose failed.' }
    Write-Output 'Helper running; pc_load.py running.'
} catch {
    Stop-Sampler
    Write-Error $_
    exit 1
}
