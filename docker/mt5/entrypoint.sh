#!/usr/bin/env bash
# TradeLab slim MT5 container: Xvfb -> Wine prefix (first boot) -> MT5 install (first boot)
# -> login config -> terminal + gRPC bridge, both supervised (restarted if they die).
set -u

export CONFIG_DIR=/config
export HOME=/config
export WINEPREFIX=/config/wine
export DISPLAY=:99
MT5_DIR="${WINEPREFIX}/drive_c/Program Files/MetaTrader 5"
MT5_EXE="${MT5_DIR}/terminal64.exe"
INI_DIR="${WINEPREFIX}/drive_c/tradelab"
INI_WIN='C:\tradelab\startup.ini'
BRIDGE_PORT="${BRIDGE_PORT:-8001}"
MT5_SETUP_URL="${MT5_SETUP_URL:-https://download.mql5.com/cdn/web/metaquotes.software.corp/mt5/mt5setup.exe}"

log() { echo "[mt5 $(date -u +%H:%M:%SZ)] $*"; }

# ---------------------------------------------------------------- display
rm -f /tmp/.X99-lock
Xvfb :99 -screen 0 1280x800x24 -nolisten tcp >/dev/null 2>&1 &
sleep 2

# ---------------------------------------------------------------- wine prefix (first boot)
if [ ! -f "${WINEPREFIX}/.tradelab-ready" ]; then
    log "creating Wine prefix (first boot)"
    wine wineboot --init >/dev/null 2>&1
    wineserver -w
    wine reg add 'HKEY_CURRENT_USER\Software\Wine' /v Version /t REG_SZ /d win10 /f >/dev/null 2>&1
    wineserver -w
    touch "${WINEPREFIX}/.tradelab-ready"
    log "Wine prefix ready"
fi

# ---------------------------------------------------------------- MT5 terminal (first boot)
if [ ! -f "${MT5_EXE}" ]; then
    log "installing MetaTrader 5 (first boot, a few minutes)"
    wget -q -O /tmp/mt5setup.exe "${MT5_SETUP_URL}" || { log "ERROR: download of mt5setup.exe failed"; exit 1; }
    wine /tmp/mt5setup.exe /auto >/dev/null 2>&1 &
    installer=$!
    for _ in $(seq 1 180); do                     # up to 15 min
        [ -f "${MT5_EXE}" ] && { sleep 15; break; }
        kill -0 "${installer}" 2>/dev/null || break
        sleep 5
    done
    pkill -f mt5setup 2>/dev/null; pkill -f terminal64.exe 2>/dev/null; wineserver -k 2>/dev/null
    rm -f /tmp/mt5setup.exe
    [ -f "${MT5_EXE}" ] || { log "ERROR: MT5 installation failed"; exit 1; }
    log "MetaTrader 5 installed"
fi

# ---------------------------------------------------------------- login config
TERMINAL_ARGS=()
if [ -n "${MT5_LOGIN:-}" ]; then
    mkdir -p "${INI_DIR}"
    printf '[Common]\r\nLogin=%s\r\nPassword=%s\r\nServer=%s\r\nKeepPrivate=1\r\nNewsEnable=0\r\n[Experts]\r\nAllowLiveTrading=1\r\nAllowDllImport=0\r\nEnabled=1\r\n' \
        "${MT5_LOGIN}" "${MT5_PASSWORD:-}" "${MT5_SERVER:-}" > "${INI_DIR}/startup.ini"
    chmod 600 "${INI_DIR}/startup.ini"
    TERMINAL_ARGS=("/config:${INI_WIN}")
    log "login configured for account ${MT5_LOGIN:0:2}****** on ${MT5_SERVER:-?}"
else
    log "no MT5_LOGIN set - the terminal starts without logging in"
fi

# ---------------------------------------------------------------- run + supervise
start_terminal() {
    log "starting MT5 terminal"
    wine "${MT5_EXE}" "${TERMINAL_ARGS[@]}" >/dev/null 2>&1 &
    TERMINAL_PID=$!
}
# Under Wine the bridge's socket is IPv6-only ([::]), so IPv4 clients (Docker port mapping, the
# bot) are refused. The bridge therefore listens on an internal port and socat exposes it on
# BRIDGE_PORT for IPv4 and IPv6 alike.
INTERNAL_PORT=$((BRIDGE_PORT + 1))
bridge_up() { (echo > "/dev/tcp/::1/${INTERNAL_PORT}") 2>/dev/null; }

start_bridge() {
    log "starting gRPC bridge (internal [::1]:${INTERNAL_PORT})"
    wine "${WINPYTHON}/python.exe" -m mt5linux.bridge --host 0.0.0.0 --port "${INTERNAL_PORT}" 2>&1 \
        | grep --line-buffered -vE "^\s*$" | sed -u 's/^/[bridge] /' &
    BRIDGE_PID=$!
    BRIDGE_STARTED=$(date +%s)
}
start_forwarder() {
    log "exposing bridge on port ${BRIDGE_PORT} (IPv4 + IPv6)"
    socat "TCP-LISTEN:${BRIDGE_PORT},fork,reuseaddr" "TCP6:[::1]:${INTERNAL_PORT}" &
    FORWARDER_PID=$!
}
stop_all() { log "stopping"; wineserver -k 2>/dev/null; kill $(jobs -p) 2>/dev/null; exit 0; }
trap stop_all TERM INT

start_terminal
sleep 20                                            # let the terminal start and log in first
start_bridge
start_forwarder

while true; do
    sleep 15
    if ! pgrep -f terminal64.exe >/dev/null; then
        log "terminal not running - restarting"
        start_terminal
        sleep 20
    fi
    if ! kill -0 "${FORWARDER_PID}" 2>/dev/null; then
        start_forwarder
    fi
    # The bridge opens its port only after MT5 has logged in; allow 3 minutes before restarting it.
    if ! bridge_up && [ $(( $(date +%s) - BRIDGE_STARTED )) -gt 180 ]; then
        log "bridge not listening after 3 min - restarting"
        pkill -f "mt5linux.bridge" 2>/dev/null
        sleep 2
        start_bridge
    fi
done
