<#
.SYNOPSIS
  Switch TradeLab to a fresh MT5 demo account (e.g. when the old one ran out of funds or expired).

.DESCRIPTION
  -Auto    Not available with TradeLab's slim MT5 image (it has no desktop automation for MT5's
           "Open an Account" wizard). Use the guided mode.
  default  Guided, any broker (IC Markets, Pepperstone ...): opens the broker's site, you create the
           demo there and paste login / password / server when asked.

  Both modes: pause the bot (if running) -> log the old account in data/accounts.log -> update .env
  -> recreate the mt5 container -> wait for the bridge -> run the live checks -> resume the bot.
  Trade history is kept: results are in R, so they continue across accounts (the bot starts a new
  account epoch for equity / drawdown / kill switch when it sees a new login).

.EXAMPLE
  powershell -ExecutionPolicy Bypass -File scripts\new-account.ps1 -Auto
.EXAMPLE
  powershell -ExecutionPolicy Bypass -File scripts\new-account.ps1
#>
param(
    [switch]$Auto,
    [string]$BrokerProfile = "icmarkets",
    [string]$DefaultServer = "ICMarketsSC-Demo",
    [string]$SignupUrl = "https://www.icmarkets.com",
    [int]$TimeoutMin = 15,
    [switch]$SkipTests
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
$EnvPath = Join-Path $Root ".env"
$LogPath = Join-Path $Root "data\accounts.log"
$Utf8NoBom = New-Object System.Text.UTF8Encoding $false

function Say($msg) { Write-Host "[new-account] $msg" }

function Get-EnvValue([string]$Key) {
    foreach ($line in [System.IO.File]::ReadAllLines($EnvPath)) {
        if ($line -match "^$Key=(.*)$") { return $Matches[1].Trim() }
    }
    return ""
}

function Set-EnvValues([hashtable]$Values) {
    $lines = New-Object System.Collections.Generic.List[string]
    $lines.AddRange([string[]][System.IO.File]::ReadAllLines($EnvPath))
    foreach ($key in $Values.Keys) {
        $found = $false
        for ($i = 0; $i -lt $lines.Count; $i++) {
            if ($lines[$i] -match "^$key=") { $lines[$i] = "$key=$($Values[$key])"; $found = $true }
        }
        if (-not $found) { $lines.Add("$key=$($Values[$key])") }
    }
    [System.IO.File]::WriteAllLines($EnvPath, $lines, $Utf8NoBom)
}

function Write-AccountLog([string]$Kind, [string]$Login, [string]$Server) {
    New-Item -ItemType Directory -Force (Split-Path $LogPath) | Out-Null
    $stamp = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
    [System.IO.File]::AppendAllText($LogPath, "$stamp  $Kind  login=$Login  server=$Server`r`n", $Utf8NoBom)
}

function Test-Port([int]$Port) {
    $client = New-Object System.Net.Sockets.TcpClient
    try {
        $wait = $client.BeginConnect("127.0.0.1", $Port, $null, $null)
        if ($wait.AsyncWaitHandle.WaitOne(2000)) { $client.EndConnect($wait); return $true }
        return $false
    } catch { return $false } finally { $client.Close() }
}

function Invoke-Quiet([string]$Command) {
    # cmd /c keeps native stderr away from PowerShell 5.1's error handling
    $out = cmd /c "$Command 2>nul"
    return @{ Code = $LASTEXITCODE; Out = ($out -join "`n") }
}

function Test-BotRunning {
    $r = Invoke-Quiet "docker compose ps --status running --services"
    return ($r.Out -split "`n") -contains "bot"
}

# ---------------------------------------------------------------- 0. checks
if (-not (Test-Path $EnvPath)) {
    Copy-Item (Join-Path $Root ".env.example") $EnvPath
    Say "created .env from .env.example - fill in POSTGRES_PASSWORD later"
}
if ((Invoke-Quiet "docker info").Code -ne 0) { throw "Docker is not running. Start Docker Desktop first." }

# ---------------------------------------------------------------- 1. pause bot, log old account
$botWasRunning = Test-BotRunning
if ($botWasRunning) {
    Say "pausing the bot (no new entries while the account changes)"
    Invoke-Quiet "docker compose exec -T bot tradelab pause" | Out-Null
}
$oldLogin = Get-EnvValue "MT5_LOGIN"
$oldServer = Get-EnvValue "MT5_SERVER"
if (-not $oldLogin) {
    $j = Invoke-Quiet "docker compose exec -T mt5 cat /config/auto_demo.json"
    if ($j.Code -eq 0 -and $j.Out) { try { $a = $j.Out | ConvertFrom-Json; $oldLogin = "$($a.login)"; $oldServer = "$($a.server)" } catch { } }
}
if ($oldLogin) { Write-AccountLog "retired" $oldLogin $oldServer; Say "old account $oldLogin ($oldServer) logged in data\accounts.log" }

# ---------------------------------------------------------------- 2. create / enter the new account
if ($Auto) {
    throw "-Auto is not available with the slim MT5 image (no desktop automation for MT5's account wizard). Run without -Auto for the guided mode."
    Say "AUTO mode: creating a new MetaQuotes-Demo account"
    # Auto-managed accounts: no login in .env; the image stores the created account's credentials itself.
    Set-EnvValues @{ MT5_LOGIN = ""; MT5_PASSWORD = ""; MT5_SERVER = "MetaQuotes-Demo"; MT5_AUTO_CREATE_DEMO = "1"; BROKER_PROFILE = "metaquotes" }
    $newLogin = ""; $newServer = ""
    $port = [int](Get-EnvValue "MT5_BRIDGE_HOST_PORT"); if (-not $port) { $port = 18001 }

    if (Test-Port $port) {
        # MT5 is running: create the account at runtime through the bridge (no restart, ~1-2 min)
        Say "MT5 is running - asking its bridge to create the account"
        $r = Invoke-Quiet "docker compose run --rm tester python scripts/create_demo.py --server MetaQuotes-Demo"
        $json = ($r.Out -split "`n" | Where-Object { $_ -match '^\{' } | Select-Object -Last 1)
        if ($json) { $a = $json | ConvertFrom-Json }
        if ($r.Code -ne 0 -or -not $a -or -not $a.login) { throw "account creation failed: $($r.Out)" }
        $newLogin = "$($a.login)"; $newServer = "$($a.server)"
    }
    else {
        # MT5 not running: first boot creates the account by itself (MT5_AUTO_CREATE_DEMO=1, no login)
        Say "starting MT5; its first boot creates the account (up to $TimeoutMin min on a fresh install)"
        $r = Invoke-Quiet "docker compose up -d mt5"
        if ($r.Code -ne 0) { throw "could not start the mt5 container - run: docker compose up -d mt5" }
        $deadline = (Get-Date).AddMinutes($TimeoutMin)
        while ((Get-Date) -lt $deadline) {
            $j = Invoke-Quiet "docker compose exec -T mt5 cat /config/auto_demo.json"
            if ($j.Code -eq 0 -and $j.Out) {
                try { $a = $j.Out | ConvertFrom-Json; $newLogin = "$($a.login)"; $newServer = "$($a.server)" } catch { }
                if ($newLogin -and $newLogin -ne $oldLogin) { break }
                $newLogin = ""
            }
            Start-Sleep -Seconds 10
        }
        if (-not $newLogin) {
            throw "No account was created within $TimeoutMin min. Check: docker compose logs --tail 100 mt5  (and the web view http://localhost:3777)"
        }
    }
}
else {
    Say "GUIDED mode ($BrokerProfile): opening $SignupUrl"
    Write-Host ""
    Write-Host "  Create a DEMO account with these settings:"
    Write-Host "    platform MetaTrader 5 | account type Raw Spread | currency USD"
    Write-Host "    balance 1,000,000 (or the largest offered) | leverage 1:100 | HEDGING"
    Write-Host "  Then copy the login, the MASTER password (not investor) and the server name."
    Write-Host ""
    Start-Process $SignupUrl
    do { $newLogin = (Read-Host "  Login (numbers only)").Trim() } until ($newLogin -match '^\d+$')
    $secure = Read-Host "  Master password" -AsSecureString
    $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    try { $password = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr) } finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr) }
    $newServer = (Read-Host "  Server [$DefaultServer]").Trim()
    if (-not $newServer) { $newServer = $DefaultServer }
    Set-EnvValues @{ MT5_LOGIN = $newLogin; MT5_PASSWORD = $password; MT5_SERVER = $newServer; MT5_AUTO_CREATE_DEMO = "0"; BROKER_PROFILE = $BrokerProfile }
    $password = $null
    $r = Invoke-Quiet "docker compose up -d --force-recreate mt5"
    if ($r.Code -ne 0) { throw "could not start the mt5 container - run: docker compose up -d mt5" }
}
Write-AccountLog "active" $newLogin $newServer
Say "new account $newLogin on $newServer saved in .env"

# ---------------------------------------------------------------- 3. wait for the bridge
$port = [int](Get-EnvValue "MT5_BRIDGE_HOST_PORT"); if (-not $port) { $port = 18001 }
Say "waiting for the MT5 bridge on localhost:$port"
$deadline = (Get-Date).AddMinutes(5)
while (-not (Test-Port $port)) {
    if ((Get-Date) -gt $deadline) { throw "bridge not reachable on localhost:$port after 5 min - see: docker compose logs --tail 100 mt5" }
    Start-Sleep -Seconds 5
}
Start-Sleep -Seconds 20   # let the terminal finish logging in

# ---------------------------------------------------------------- 4. verify
$ok = $true
if (-not $SkipTests) {
    Say "running live checks (demo, hedging, Algo Trading, symbols, data)"
    docker compose run --rm tester pytest tests/live -m live -q
    $ok = ($LASTEXITCODE -eq 0)
}

# ---------------------------------------------------------------- 5. resume
if ($botWasRunning -and $ok) {
    Say "resuming the bot"
    Invoke-Quiet "docker compose exec -T bot tradelab resume" | Out-Null
}
Write-Host ""
if ($ok) {
    Say "DONE. Account $newLogin ($newServer) is active."
} else {
    Say "Account $newLogin is set, but some live checks FAILED (see above). The bot stays paused."
    Say "Common fixes: turn on 'Algo Trading' in http://localhost:3777, check hedging, fix symbol names in config\brokers\$(Get-EnvValue 'BROKER_PROFILE').yaml"
}
Say "Old and new accounts are listed in data\accounts.log"
