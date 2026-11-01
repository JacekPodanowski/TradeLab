"""tradelab command line.

  tradelab broker   list | accounts | login | check | symbols | use | fake-server
  tradelab spreads  log | summary (IC Markets against Pepperstone EU, measured: T-136)
  tradelab trader   serve (the Trader's own command) | status | pull | push-config | takeover | handback
  tradelab sync     worker (the Lab's lab-sync service)
  tradelab research status | on | off | auto | add | list | remove | default | backfill | holdout | worker
                    backtest | job | jobs | topup
  tradelab dashboard [serve | set-password]
  tradelab lab-api  [--host H --port P] (the VPS Lab's token-protected API for the PC's panel)
  tradelab analyze  [--brief] | worker (the Lab's analyzer service)

Inside Docker the environment comes from .env (env_file). Run from a local Python, the repo's .env is
read too (real environment variables win).
"""
from __future__ import annotations

import argparse
import asyncio
import difflib
import getpass
import json
import logging
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
ALIASES = {"NAS100": ["USTEC", "NAS100", "US100", "USTECH", "NDX100"], "GER40": ["DE40", "GER40", "DAX40", "GER30"],
           "EU50": ["STOXX50", "EUSTX50", "EU50", "ESTX50"], "US30": ["US30", "DJ30", "WS30"],
           "US500": ["US500", "SPX500", "US500.cash"], "UK100": ["UK100", "FTSE100"]}


def _load_dotenv() -> None:
    from .paths import repo_root
    path = repo_root() / ".env"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())


def _logging(level: str | None = None) -> None:
    logging.basicConfig(level=(level or os.environ.get("LOG_LEVEL", "INFO")).upper(),
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")


def _ok(flag: bool) -> str:
    return "OK  " if flag else "FAIL"


# ======================================================================
# broker
# ======================================================================
def _broker_list(args) -> int:
    from .broker.profiles import list_profiles, load_profile
    main, backup = os.environ.get("BROKER", ""), os.environ.get("BROKER_BACKUP", "")
    for name in list_profiles():
        p = load_profile(name)
        role = "main" if name == main else "backup" if name == backup else ""
        missing = p.missing()
        state = "configured" if not missing else "missing " + ", ".join(missing)
        print(f"{name:<12} {role:<7} {p.env:<5} {p.title:<36} {state}")
    return 0


def _open(name: str | None, need_account: bool = True):
    from .broker.registry import broker_name, open_broker
    return open_broker(name or broker_name(), need_account=need_account)


def _broker_accounts(args) -> int:
    from .broker.profiles import list_profiles, load_profile

    async def go():
        async with _open(args.name, need_account=False) as b:
            return await b.list_accounts()
    accounts = asyncio.run(go())
    if not accounts:
        print("The token reaches no accounts. Did you tick the demo accounts in the Playground?")
        return 1
    profiles = {n: load_profile(n) for n in list_profiles()}
    print(f"{'account id':<12} {'login':<12} {'type':<5} broker")
    for a in accounts:
        print(f"{a['account_id']:<12} {a['login']:<12} {'live' if a['live'] else 'demo':<5} {a['broker']}")
    print("\nPaste into .env:")
    for name, p in profiles.items():
        match = [a for a in accounts if name[:5].lower() in a["broker"].lower().replace(" ", "") and not a["live"]]
        if len(match) == 1:
            flag = "" if p.account_id == match[0]["account_id"] else "   <- not set yet"
            print(f"  {p.env_prefix}_ACCOUNT_ID={match[0]['account_id']}{flag}")
    return 0


def _broker_login(args) -> int:
    from .broker.ctrader.auth import authorize_url, code_from_redirect, exchange_code
    from .broker.profiles import load_profile
    from .envfile import set_value
    from .paths import repo_root
    profile = load_profile(args.name or os.environ.get("BROKER") or "icmarkets")
    creds = profile.credentials
    if not creds.client_id or not creds.client_secret:
        print(f"Fill in {creds.source}_CLIENT_ID and {creds.source}_CLIENT_SECRET first (docs/BROKER.md).")
        return 1
    print("1. Open this link, log in with your cTrader ID, tick your accounts and allow access:\n")
    print("   " + authorize_url(creds.client_id, args.redirect_uri) + "\n")
    print(f"2. The browser then goes to {args.redirect_uri}?code=... (the page itself may not load; that's fine).")
    got = input("3. Paste that whole address here: ").strip()
    data = exchange_code(creds, code_from_redirect(got), args.redirect_uri)
    print(f"\nNew tokens (valid about {int(data.get('expiresIn', 0)) // 86400} days).")
    if input(f"Write them into .env as {creds.source}_ACCESS_TOKEN / _REFRESH_TOKEN? [y/N] ").strip().lower() == "y":
        env = repo_root() / ".env"
        set_value(env, f"{creds.source}_ACCESS_TOKEN", data["accessToken"])
        set_value(env, f"{creds.source}_REFRESH_TOKEN", data["refreshToken"])
        print(f"Saved to {env}. Restart the Trader/Lab containers to use them.")
    else:
        print(f"{creds.source}_ACCESS_TOKEN={data['accessToken']}\n{creds.source}_REFRESH_TOKEN={data['refreshToken']}")
    return 0


def _broker_check(args) -> int:
    async def go():
        rows = []
        b = _open(args.name)
        t0 = time.monotonic()
        try:
            await b.connect()
            rows.append((True, "connect + authorise", f"{(time.monotonic() - t0) * 1000:.0f} ms"))
            acc = await b.account()
            rows.append((acc.is_demo or b.profile.env == "live", "account",
                         f"{acc.login} ({'demo' if acc.is_demo else 'LIVE'}) {acc.currency} {acc.balance:,.2f}"
                         f" · {acc.broker_title} · leverage 1:{acc.leverage or '?'}"))
            rows.append((acc.hedging, "hedging account", "yes" if acc.hedging else "NO: netting would merge positions"))
            rows.append((acc.trading_allowed, "trading allowed", "yes" if acc.trading_allowed else "no"))
            sym = args.symbol or next(iter(b.profile.symbols), "EURUSD")
            try:
                q = await b.quote(sym)
                rows.append((True, f"quote {sym}", f"{q.bid} / {q.ask}"))
            except Exception as e:
                rows.append((False, f"quote {sym}", str(e)))
            t1 = time.monotonic()
            await b.account()
            rows.append((True, "latency", f"{(time.monotonic() - t1) * 1000:.0f} ms"))
        except Exception as e:
            rows.append((False, "broker", f"{type(e).__name__}: {e}"))
        finally:
            await b.close()
        return rows
    rows = asyncio.run(go())
    for ok, what, detail in rows:
        print(f"{_ok(ok)} {what:<20} {detail}")
    return 0 if all(ok for ok, _, _ in rows) else 1


def _broker_symbols(args) -> int:
    from .broker.profiles import profiles_dir

    async def go():
        async with _open(args.name) as b:
            return b, await b.broker_symbols()
    b, names = asyncio.run(go())
    have = set(names)
    bad, fixes = 0, {}
    for logical, name in b.profile.symbols.items():
        if name in have:
            print(f"OK   {logical:<8} {name}")
            continue
        bad += 1
        cands = [x for x in ALIASES.get(logical, [logical]) if x in have] or difflib.get_close_matches(name, names, 3, 0.6)
        print(f"FAIL {logical:<8} {name!r} not offered" + (f"; candidates: {', '.join(cands)}" if cands else ""))
        if len(cands) == 1:
            fixes[logical] = cands[0]
    for logical, reason in b.profile.unavailable.items():
        print(f"--   {logical:<8} unavailable: {reason}")
    if fixes and args.fix:
        path = profiles_dir() / f"{b.name}.yaml"
        text = path.read_text(encoding="utf-8")
        import re
        for logical, name in fixes.items():
            text = re.sub(rf"^(\s+{logical}:\s*)\S+", rf"\g<1>{name}", text, count=1, flags=re.M)
        path.write_text(text, encoding="utf-8")
        print(f"\nFixed {len(fixes)} name(s) in {path}.")
        bad -= len(fixes)
    elif fixes:
        print("\nRun with --fix to write the single-candidate fixes into the profile.")
    return 0 if bad == 0 else 1


def _broker_use(args) -> int:
    from .broker.profiles import list_profiles
    from .envfile import set_value
    from .paths import repo_root
    if args.name not in list_profiles():
        print(f"Unknown broker {args.name!r}. Known: {', '.join(list_profiles())}")
        return 1
    if not args.yes and input(f"Set BROKER={args.name} in .env (the main broker)? [y/N] ").strip().lower() != "y":
        return 1
    set_value(repo_root() / ".env", "BROKER", args.name)
    print(f"BROKER={args.name}. Restart the Trader to switch: docker compose restart trader")
    return 0


def _broker_fake(args) -> int:
    from .broker.ctrader.fake_server import serve
    asyncio.run(serve(args.host, args.port))
    return 0


def _spreads_log(args) -> int:
    from .broker.spreads import run_logger, run_via_trader
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    n = run_logger(args.minutes) if args.own_pair else run_via_trader(args.minutes)
    print(f"{n} samples; results/brokers/SPREADS.md")
    return 0


def _spreads_switch(args) -> int:
    from .broker.spreads import switch
    got = switch(args.action == "on")
    print(f"quotes on the Trader: {'ON' if got['on'] else 'OFF'}" + (" (changed)" if got["changed"] else " (already)"))
    return 0


def _spreads_summary(args) -> int:
    from .broker.spreads import store_dir, write_summary
    print(write_summary(store_dir(), days=args.days).with_name("SPREADS.md").read_text(encoding="utf-8"))
    return 0


# ======================================================================
# trader (the Trader's own serve command + Lab-side controls)
# ======================================================================
def _trader_serve(args) -> int:
    import uvicorn

    from .node.settings import TraderSettings
    s = TraderSettings.from_env()
    if reason := s.problem():
        print(f"tradelab trader: refusing to start. {reason}", file=sys.stderr)
        return 2
    _logging()
    uvicorn.run("tradelab.node.api:create_app", factory=True, host=args.host, port=args.port, log_level="info",
                access_log=False)
    return 0


def _lab():
    from .sync.lab import Lab
    return Lab()


def _trader_status(args) -> int:
    lab = _lab()
    if not lab.clients():
        print("No TRADER_URL in .env.")
        return 1
    for role in lab.clients():
        _print_trader(role, lab.check(role), lab.state.get("active", "primary"))
    return 0


def _print_trader(role: str, t: dict, active: str) -> None:
    print(f"{role} Trader  {t.get('url')}  active={'yes' if active == role else 'no'}")
    if not t.get("online"):
        print(f"  OFFLINE since {t.get('offline_since')}: {t.get('last_error')}")
        return
    if True:
        st = t["status"]
        b, j, acc = st["broker"], st["journal"], st.get("account") or {}
        print(f"  node {st['node']} · {st['mode'].upper()} ({st.get('mode_reason')}) · heartbeat {st['heartbeat_age_s']}s ago")
        print(f"  broker {b['name']}: {'connected' if b['connected'] else 'NOT connected: ' + str(b['error'])}"
              + (f" · account {acc.get('login')} equity {acc.get('equity')}" if acc else ""))
        print(f"  positions {len(st['positions'])} · pending orders {st['orders']} · can open: {st['can_open']} ({st['can_open_reason']})")
        applied = (st["bundle"]["applied"] or {}).get("sha256")
        print(f"  bundle applied {applied[:12] if applied else 'none'}" + (f" · pending {st['bundle']['pending'][:12]}" if st["bundle"]["pending"] else ""))
        print(f"  journal: {j['uncollected']} rows not collected (oldest {j['oldest_uncollected']}) · disk {st['disk']['used_pct']}%"
              + (f" · FLAGS {', '.join(st['flags'])}" if st["flags"] else ""))


def _trader_pull(args) -> int:
    res = _lab().pull("backup" if args.backup else "primary")
    print(json.dumps(res, indent=1))
    return 0


def _trader_push(args) -> int:
    res = _lab().push(force=args.force)
    print(json.dumps(res, indent=1))
    return 0


def _trader_mode(args) -> int:
    lab = _lab()
    role = "backup" if args.backup else lab.state.get("active", "primary")
    c = lab.client(role)
    res = (c.standby if args.action == "standby" else c.resume)(args.reason or "by hand (CLI)")
    print(f"{role} Trader: {res['mode'].upper()}" + ("" if res.get("changed") else " (it already was)"))
    return 0


def _trader_takeover(args) -> int:
    if not args.yes and input("Move trading to the backup Trader on this PC? [y/N] ").strip().lower() != "y":
        return 1
    for s in _lab().takeover():
        print("  " + s)
    return 0


def _trader_repair(args) -> int:
    """I-014: rebuild every closed trade in the Lab's journal from the broker's deals; --write corrects them."""
    from .paths import data_dir
    from .sync import repair
    lab = _lab()
    clients = lab.clients()
    if args.trader not in clients:
        print(f"No Trader {args.trader!r} in .env (TRADER_URL / TRADER_BACKUP_URL).", file=sys.stderr)
        return 1
    client = clients[args.trader]
    lab.import_journal(args.trader)                          # the typed tables are current first
    p = repair.plan(lab.db.engine, lambda pid: [repair.deal_from(d) for d in client.deals(pid)], since=args.since)
    print(repair.report(p))
    if not args.write:
        print("dry run: nothing written (add --write to correct these rows; a backup of trade_fixes is made first)")
        return 0
    if not p["changes"]:
        print("nothing to write")
        return 0
    try:
        done = repair.apply(lab.db.engine, p["changes"], data_dir())
    except RuntimeError as e:
        print(f"tradelab trader repair-trades: {e}", file=sys.stderr)
        return 1
    print(f"wrote {done['written']} corrections (backup: {done['backup']}); the analyzer reads them on its next run")
    return 0


def _trader_handback(args) -> int:
    if not args.yes and input("Move trading back to the primary Trader? [y/N] ").strip().lower() != "y":
        return 1
    for s in _lab().handback():
        print("  " + s)
    return 0


def _sync_worker(args) -> int:
    import signal
    import threading

    from .codeversion import CodeWatch, write_lab_md
    from .gitsync import GitLink, config as git_config, lab_sync_wait
    from .paths import data_dir, repo_root
    _logging()
    lab = _lab()
    root = repo_root()
    gitlink = GitLink(root, data=data_dir())     # data/: `tradelab vps pull` asks for a pull now
    watch = CodeWatch(root, data_dir(), "lab-sync")
    lab.state["next_pull"] = {}                  # collect once as soon as the Lab starts, then every 4 h
    since_at = 0.0
    spreads = None                               # the spread collector (VPS only; idle while the Trader's quotes are off)
    stop = threading.Event()
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda *_: stop.set())
    logging.getLogger("tradelab.lab").info("lab-sync started: %s", ", ".join(f"{r}={c.url}" for r, c in lab.clients().items())
                                           or "no TRADER_URL set, idle")
    while not stop.is_set():
        try:
            if lab.clients():
                for k, v in lab.tick().items():
                    logging.getLogger("tradelab.lab").info("%s: %s", k, v)
            vps = gitlink.mode != "local"                # the PC leaves LAB.md / SINCE.md to the VPS (they'd block its fast-forwards)
            if vps:
                write_lab_md(root, data_dir(), git_config(root), gitlink.last_error)   # results/LAB.md, published with results/
            if vps and time.monotonic() - since_at > 300:   # results/SINCE.md: what changed since the Executor's / Inventor's last run
                since_at = time.monotonic()
                from .research.since import write_since_md
                write_since_md(root)
            if vps and lab.clients():                    # spread samples from the Trader's /quotes, only while it is switched on
                try:
                    from .broker.spreads import AutoCollector
                    spreads = spreads or AutoCollector()
                    spreads.tick()
                except Exception as e:                   # noqa: BLE001 - never stops the sync loop
                    logging.getLogger("tradelab.lab").debug("spreads: %s", e)
            for k, v in gitlink.tick().items():
                if k == "git:error":
                    lab.alert("GIT_FAILED", v)
                else:
                    logging.getLogger("tradelab.lab").info("%s: %s", k, v)
            new = watch.check()
            if new == "code":                    # Docker starts lab-sync again on main's new code
                stop.set()
                continue
            if new == "deps":
                lab.alert("LAB_REBUILD", "pyproject.toml changed on main: docker compose up -d --build")
        except Exception as e:
            logging.getLogger("tradelab.lab").exception("lab-sync tick: %s", e)
        lab_sync_wait(stop, lab.cfg()["status_every_s"], data_dir())   # a pull ask cuts the wait short
    return 0


# ======================================================================
# research
# ======================================================================
def _rcfg():
    from .paths import repo_root
    from .research import config as rc
    return repo_root(), rc, rc.load(repo_root())


def _research_status(args) -> int:
    from zoneinfo import ZoneInfo

    from .paths import data_dir
    from .research.schedule import state
    from .research.worker import read_status
    root, rc, cfg = _rcfg()
    st = state(cfg, datetime.now(UTC))
    print(f"Research {'ON' if st.on else 'OFF'}: {st.reason}")
    if st.next_change:
        print(f"  next change: {st.next_change.astimezone(ZoneInfo(cfg['timezone'])):%a %d %b %H:%M} ({cfg['timezone']})")
    w = read_status(data_dir())
    if w:
        running = w.get("jobs_running") or ([w["current_job"]] if w.get("current_job") else [])
        for c in w.get("cores") or []:
            if isinstance(c, dict) and c.get("now"):
                job = c["now"]
                p = "" if job.get("progress") is None else f" ({job['progress'] * 100:.0f}%)"
                print(f"  core {c['n']}: {job['title']}{p}" + (f" (helping {job['lane']})" if job.get("helping") else ""))
        if not running and w.get("idle_reason"):
            print(f"  idle: {w['idle_reason']}")
        last = w.get("last_result")
        if last:
            print(f"  last: {last.get('kind')} {last.get('cell') or ''} -> {last.get('result')} ({last.get('at')})")
        for kind, why in (w.get("waiting") or {}).items():
            print(f"  waiting.{kind}: {why}")
        mem = w.get("memory")                            # the tasks share LAB_RAM_MB (research/memory.py, T-116)
        if mem:
            r = mem.get("reserved")
            print(f"  memory: {mem['free_mb']} of {mem['budget_mb']} MB free"
                  + (f"; kept for {r['title']} (~{r['need_mb']} MB, since {r['since']})" if r else ""))
        for label, occ in (("this hour", w.get("occupancy")), ("last 24 h", _occupancy_day(data_dir()))):
            if occ and occ.get("hours"):
                print(f"  cores {label}: {occ['avg_busy']} of {occ['slots']} busy on average, "
                      f"{occ['idle_while_waiting']} idle while work waited, {occ['started']} tasks started, "
                      f"wait {occ['wait_mean_s']} s mean")
        print(f"  worker updated {w['updated_at']}")
    else:
        print("  the research worker hasn't written a status yet (is the `research` service running?)")
    return 0


def _occupancy_day(data, hours: int = 24) -> dict | None:
    """The last hours' lines of data/research/occupancy.jsonl (research/worker.py) as one, weighted by their hours."""
    try:
        lines = (data / "research" / "occupancy.jsonl").read_text(encoding="utf-8").splitlines()[-hours:]
        rows = [r for r in (json.loads(x) for x in lines if x.strip()) if r.get("hours")]
    except (OSError, ValueError):
        return None
    if not rows:
        return None
    h = sum(r["hours"] for r in rows)
    n = sum(r.get("started") or 0 for r in rows)

    def avg(k, by="hours"):
        vals = [(r[k], r.get(by) or 0) for r in rows if r.get(k) is not None]
        w = sum(x for _, x in vals)
        return round(sum(v * x for v, x in vals) / w, 2) if w else None
    return {"hours": round(h, 2), "slots": rows[-1].get("slots"), "avg_busy": avg("avg_busy"),
            "idle_while_waiting": avg("idle_while_waiting"), "started": n,
            "wait_mean_s": round(avg("wait_mean_s", "started")) if avg("wait_mean_s", "started") is not None else None}


def _until(args, cfg, rc):
    now = datetime.now(UTC)
    if args.for_:
        return now + rc.parse_duration(args.for_)
    if args.until:
        return rc.until_local(args.until, cfg["timezone"], now)
    return None


def _research_onoff(args) -> int:
    root, rc, cfg = _rcfg()
    state = "on" if args.action == "on" else "off"
    cfg = rc.set_override(cfg, state, _until(args, cfg, rc))
    rc.save(root, cfg, f"{'start' if state == 'on' else 'pause'} by hand (CLI)")
    return _research_status(args)


def _research_auto(args) -> int:
    root, rc, cfg = _rcfg()
    rc.save(root, rc.clear_override(cfg), "follow the schedule again (CLI)")
    return _research_status(args)


def _research_add(args) -> int:
    root, rc, cfg = _rcfg()
    if bool(args.days) == bool(args.date):
        print("Give either --days (recurring) or --date (one-off).")
        return 1
    if args.days:
        cfg, wid = rc.add_window(cfg, args.days, args.start, args.end, args.state)
    else:
        cfg, wid = rc.add_once(cfg, args.date, args.start, args.end, args.state)
    rc.save(root, cfg, f"add window {wid} (CLI)")
    print(f"Added {wid}.")
    return _research_list(args)


def _research_list(args) -> int:
    from .research.schedule import window_on
    root, rc, cfg = _rcfg()
    print(f"timezone {cfg['timezone']} · default {cfg['default']} (outside windows)")
    for w in cfg["windows"]:
        print(f"  {w['id']:<4} {','.join(w['days']):<28} {w['start']}-{w['end']}  {'on' if window_on(cfg, w) else 'off'}")
    for w in cfg["once"]:
        print(f"  {w['id']:<4} {w['date']:<28} {w['start']}-{w['end']}  {'on' if window_on(cfg, w) else 'off'}")
    if not cfg["windows"] and not cfg["once"]:
        print("  no windows")
    if cfg.get("override"):
        print(f"  override: {cfg['override']}")
    return 0


def _research_remove(args) -> int:
    root, rc, cfg = _rcfg()
    rc.save(root, rc.remove_window(cfg, args.id), f"remove window {args.id} (CLI)")
    return _research_list(args)


def _research_default(args) -> int:
    root, rc, cfg = _rcfg()
    rc.save(root, rc.set_default(cfg, args.value), f"default {args.value} (CLI)")
    return _research_list(args)


def _research_backfill(args) -> int:
    from .paths import data_dir, repo_root
    from .research.backfill import PERIODS, Backfill, load_engine
    bf = Backfill(repo_root(), data_dir(), None, load_engine())
    if args.next:
        bf.prioritize(args.next)
        print(f"{args.next} moved to the front of the backfill queue.")
    g = bf.grid()
    print(f"{g['cells']} cells: " + ", ".join(f"{k} {v}" for k, v in sorted(g["totals"].items()))
          + ("" if g["engine"] else "   (backtest engine not built yet: bars are cached meanwhile)"))
    print(f"{'strategy':<28} " + " ".join(f"{p:<18}" for p in PERIODS))
    for r in g["rows"]:
        print(f"{r['row']:<28} " + " ".join(f"{str(r['periods'][p]['done']) + '/' + str(r['periods'][p]['cells']) + ' ' + r['periods'][p]['state']:<18}"
                                             for p in PERIODS))
    if g["next"]:
        print("next: " + ", ".join(g["next"][:3]))
    return 0


def _research_holdout(args) -> int:
    """The final check of a version on the sealed last 6 months (I-002). Every opening is recorded."""
    from .paths import data_dir, repo_root
    from .research.backfill import HOLDOUT_MONTHS, Backfill, load_engine
    from .research.worker import make_cache_factory
    root, data = repo_root(), data_dir()
    bf = Backfill(root, data, make_cache_factory(root, data), load_engine())
    opened = (bf.state.get("holdout") or {}).get(args.version, {}).get("opened") or []
    if not args.yes:
        print(f"The holdout (the last {HOLDOUT_MONTHS} full months) is the final check of {args.version}: once seen, "
              "it is no longer out of sample. Open it only when the version is final.")
        if opened:
            print(f"Already opened on: {', '.join(opened)}")
        print("Run again with --yes to open it.")
        return 1
    res = bf.open_holdout(args.version)
    if res["opened_before"]:
        print(f"note: opened before ({', '.join(res['opened_before'])}); this look is not out of sample any more")
    for key, c in res["cells"].items():
        s = c["summary"] or {}
        what = f"{s['r']:+.2f}R on {s['trades']} trades" if s else c["state"]
        print(f"{key:<44} {c['start'][:7]} .. {c['end'][:7]}  {what}" + (f"  ! {c['data_warning']}" if c["data_warning"] else ""))
    from .evidence.exam import exam                     # NOTE T-20: the gate commit.holdout (docs/EVIDENCE.md §2)
    print("the exam (backtests the window before the holdout, and the variants for PBO) ...")
    v = exam(root, data, args.version, res["cells"])
    print(f"commit.holdout: {v.result.upper()}: {v.why}")
    for st in v.steps:
        print(f"  {st['method']:<6} {'ok' if st['ok'] else 'no' if st['ok'] is False else '..'}  {st['why']}")
    return 0 if v.passed else 2


def _research_worker(args) -> int:
    from .research.worker import ResearchWorker
    _logging()
    ResearchWorker().run_forever()
    return 0


def _research_helper(args) -> int:
    from .research import helper
    _logging()
    return helper.main()


def _bars_pull(args) -> int:
    """`tradelab bars pull`: the PC fills its data/bars with every month the VPS's cache holds and the PC lacks."""
    from .paths import data_dir, repo_root
    from .research import pcbars
    _load_dotenv()
    return pcbars.main(args.symbols, args.since, repo_root(), data_dir())


def _vps_pull(args) -> int:
    """`tradelab vps pull`: the VPS Lab pulls main now (through the lab-api), instead of within pull_every_min."""
    from .dashboard.remote import LabClient, LabUnreachable
    from .dashboard.settings import lab_url_from_env
    url, token = lab_url_from_env(), (os.environ.get("LAB_TOKEN") or "").strip()
    if not url or not token:
        print("no link to the VPS here (LAB_VPS_HOST and LAB_TOKEN in .env, docs/VPS.md): the VPS pulls main by "
              "itself every 5 minutes, or on the VPS: `docker compose exec lab-sync git pull`")
        return 2
    client = LabClient(url, token, timeout=30)
    try:
        a = client.call("pull_now")
        end = time.monotonic() + args.wait
        while a.get("pending") and time.monotonic() < end:
            time.sleep(3)
            b = client.call("pull_state") or {}
            if b.get("id") == a["id"]:
                a = b
    except LabUnreachable as e:
        print(e)
        return 1
    if a.get("pending"):
        print(f"asked at {a['asked_at']}, no answer in {args.wait:.0f} s: lab-sync may be down (`docker compose ps` on the VPS)")
        return 1
    if a.get("error"):
        print(f"the VPS could not pull: {a['error']}")
        return 1
    r = a.get("result") or {}
    if r.get("held"):
        print(f"the VPS did not pull: {r['held']}")
        return 1
    if not r.get("changed"):
        print(f"the VPS is already on main ({r.get('to') or r.get('from') or 'up to date'})")
        return 0
    print(f"the VPS pulled main: {r.get('from')} -> {r.get('to')}"
          + (" (new code: its services and the PC helper restart on it within about a minute)" if r.get("code") else ""))
    return 0


def _helper_control(payload: dict, data) -> int | None:
    """Sleep / Full power live on the VPS (owner, 2026-10-17): from the owner's PC they go over the helper link and
    are mirrored here at once. None: no link is set here (the VPS itself, or a dev setup): write the local files."""
    from .research import helper, remote
    if remote.enabled():
        return None
    try:
        link = remote.Link.from_env()
        helper.apply_ctl(data, link.call("/helper/control", payload)["ctl"])
    except remote.LinkError as e:
        if "must be set" in str(e):
            return None
        print(f"tradelab: the VPS did not take it: {e}", file=sys.stderr)
        return 1
    return 0


def _research_full(args) -> int:
    """Full power on the PC helper (docs/CORES.md -> The PC helper): all its cores, no back-off, for 1-12 h."""
    from .paths import data_dir
    from .research import config as rc
    from .research import helper
    data = data_dir()
    if args.off or args.for_:
        hours = None if args.off else rc.parse_duration(args.for_).total_seconds() / 3600
        sent = _helper_control({"full": {"hours": hours}}, data)
        if sent is None:
            helper.set_full(data, hours)
        elif sent:
            return 1
    until = helper.full_until(data)
    print(f"Full power: {'on until ' + until.isoformat(timespec='minutes') if until else 'off'}")
    _helper_line(data)
    return 0


def _research_sleep(args) -> int:
    """The PC helper sleeps (docs/VPS.md -> The PC helps; T-102): its tasks go back to the VPS, its workers exit.
    Set on the VPS through the helper link (the panel's Sleep is the same). Only the PC: the VPS's own pause is `tradelab research off --for 3h` on the VPS (or the panel's "Pause VPS
    research")."""
    from .paths import data_dir
    from .research import config as rc
    from .research import helper
    data = data_dir()
    if args.wake or args.for_ or args.on:
        hours = rc.parse_duration(args.for_).total_seconds() / 3600 if args.for_ and not args.wake else None
        sent = _helper_control({"sleep": {"hours": hours, "on": not args.wake}}, data)
        if sent is None:
            helper.set_sleep(data, hours, on=not args.wake)
        elif sent:
            return 1
    sl = helper.sleep_state(data)
    print("PC helper sleep: " + ("off (awake)" if sl is None else f"on until {sl['until']}" if sl.get("until")
                                 else "on until woken (`tradelab research sleep --wake`)"))
    _helper_line(data)
    if helper.read_state(data) is None:
        print("This runs where the PC helper runs (the owner's PC). To pause the VPS's research: "
              "`tradelab research off --for 3h` on the VPS, or the panel's \"Pause VPS research\".")
    return 0


def _helper_line(data) -> None:
    from .research import helper
    st = helper.read_state(data) or {}
    if st:
        load = st.get("load") or {}
        print(f"PC helper {st.get('name')}: {st.get('mode')}, {st.get('cores')} cores (usual {st.get('usual')}, "
              f"at most {st.get('most')}), running {len(st.get('running') or [])}; link "
              f"{'ok' if (st.get('link') or {}).get('ok') else (st.get('link') or {}).get('error')}; "
              f"others' CPU {load.get('others_cpu')}%, RAM free {load.get('free_mb')} MB ({st.get('at')})")
    else:
        print("PC helper: not running here (data/helper/state.json missing)")


# T-07: one backtest, research jobs, the hourly top-up
def _research_backtest(args) -> int:
    from .analyzer.stats import Z
    from .backtest.run import backtest
    try:
        s = backtest(Path(args.file), args.symbol, args.tf, _day(args.from_), _day(args.to))
    except (ValueError, LookupError) as e:                  # the holdout, a bad file, bars not cached
        print(f"tradelab: {e}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps({k: v for k, v in s.items() if k != "trade_log"}, indent=1))
        return 0
    n = s["trades"]
    ci = f"   mean {s['mean_r']:+.3f}R/trade ±{Z * s['sd_r'] / n ** 0.5:.3f} (90%)" if s["sd_r"] is not None else ""
    print(f"{args.file} {args.symbol} {args.tf}  {s['start'][:10]} .. {s['end'][:10]}")
    print(f"  {s['r']:+.2f}R on {n} trades   PF {s['pf']}   max DD {s['max_dd_r']:.2f}R{ci}"
          + ("   (n<100: too few trades to conclude anything)" if n < 100 else ""))
    print("  exits: " + ", ".join(f"{k} {v}" for k, v in s["exits"].items()) + f"   skipped {s['skipped']}")
    if s["data_warning"]:
        print(f"  ! data: {s['data_warning']}")
    return 0


def _day(s: str) -> datetime:
    return datetime.fromisoformat(s).replace(tzinfo=UTC)


def _research_jobs(args) -> int:
    from .paths import data_dir, repo_root
    from .research import jobs
    root, data = repo_root(), data_dir()
    st, waiting = jobs.load_state(data), {p.stem for p in jobs.pending(root, data)}
    files = jobs.job_files(root)
    if not files:
        print("no research jobs (control/jobs/<id>.yaml; the format is in docs/RESEARCH.md)")
    for p in files:
        e = st.get(p.stem) or {}
        what = "waiting" if p.stem in waiting and not e.get("runs") else (
            f"{e.get('state')} ({len(e.get('runs') or {})} runs)" if p.stem in waiting else e.get("state"))
        print(f"{p.stem:<28} {what:<22} " + (e.get("reason") or (f"results/jobs/{p.stem}.md" if e.get("state") == "done" else "")))
    print(f"sweep variants tried so far: {jobs.variants_tried(data)}")
    return 0


def _research_job(args) -> int:
    """Run one job now, in the foreground (the research worker would take it in turn)."""
    from .backtest.run import default_cache
    from .paths import data_dir, repo_root
    from .research import jobs
    root, data = repo_root(), data_dir()
    path = root / "control" / "jobs" / f"{args.id}.yaml"
    if not path.exists():
        print(f"tradelab: no control/jobs/{args.id}.yaml", file=sys.stderr)
        return 1
    try:
        job = jobs.parse(root, path)
    except jobs.JobError as e:
        print(f"refused: {e}")
        return 1
    print(f"{job.id}: {job.kind}, {len(job.runs)} runs")
    done = jobs.step(root, data, default_cache(root, data), only=job.id,
                     progress=lambda _, x: print(f"  {100 * x:.0f}%", end="\r", flush=True))
    print(done or f"{job.id} was answered already (edit the file to run it again)")
    print(f"answer: results/jobs/{job.id}.md")
    return 0


def _research_candidates(args) -> int:
    """Versions profitable in every backfill period, and their placebo / cost-stress jobs (research/candidates.py)."""
    from .paths import repo_root
    from .research import candidates as cd
    root = repo_root()
    names = cd.candidates(root)
    print("candidates (profitable in 1Y, 3Y, 5Y and 10Y): " + (", ".join(names) or "none"))
    if args.write:
        print("jobs written: " + (", ".join(cd.write_jobs(root)) or "none (each is covered already)"))
    if args.switch:
        r = cd.switch_better(root)
        for fam, new, olds in r["switched"]:
            print(f"switched: {fam} v{new} replaces {', '.join(f'v{o}' for o in olds)}")
        for fam, new, why in r["waiting"]:
            print(f"not switched: {fam} v{new}: {why}")
        print("" if r["switched"] or r["waiting"] else "no newer version is better than an older one yet")
    return 0


def _research_discover(args) -> int:
    """The formation-discovery scans (formations/discover.py): each one's state; --run runs them in this process."""
    from .formations import discover as dc
    from .paths import data_dir, repo_root
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")      # the summary holds an arrow
    root, data = repo_root(), data_dir()
    scans = dc.scans(root)
    if args.symbol or args.tf:
        scans = [s for s in scans if (not args.symbol or s.symbol == args.symbol) and (not args.tf or s.tf == args.tf)]
        if not scans and args.symbol and args.tf:
            scans = [dc.Scan(args.symbol, args.tf)]
    if not args.run:
        for s in scans:
            st = dc.state(data, s)
            said = ("not run" if st is None else f"error: {st['error']}" if st.get("error") else
                    f"{st['at'][:10]}: {st['events']} events, {len(st['candidates'])} candidates")
            print(f"{s.id}  {s.symbol} {s.tf}  {said}")
        wait = dc.waiting(root) if dc.paced(root) else []
        print(f"paced: the next new scan waits for {len(wait)} filed candidate(s) still untested" if wait else
              "" if scans else "no scan in control/discover.yaml")
        ix = dc.index(root, data)
        print(f"counted: {ix['trials']} discovery candidates of {ix['pool']} trials in the pool formations "
              "(results/formations/discover/INDEX.md)")
        return 0
    todo = scans if (args.symbol or args.tf) else dc.due(root, data)
    for s in todo:
        print(dc.summary(dc.run(root, data, s)))
    print("" if todo else "no scan is due")
    return 0


def _research_since(args) -> int:
    from .paths import repo_root
    from .research import since
    root = repo_root()
    if args.write:
        print("results/SINCE.md " + ("written" if since.write_since_md(root) else "unchanged"))
    else:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")      # the page holds arrows; a Windows console is cp1252
        print(since.since_md(root), end="")
    return 0


def _research_sources(args) -> int:
    """Which idea sources (the free agents, the Inventor, formations ...) give families that hold up
    (research/sources.py); reads only strategies/, control/ and results/ on main, so it answers anywhere."""
    from .archive import rule
    from .paths import repo_root
    from .research import sources
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(sources.report(repo_root(), rule(repo_root())["proof_trades"]), end="")
    return 0


def _research_compare(args) -> int:
    """results/COMPARE.md (research/compare.py): every trading version and candidate against holding its symbol and
    its random entries; reads only results/ on main, so it answers anywhere."""
    from datetime import datetime, timezone
    from .archive import rule
    from .paths import repo_root
    from .research import compare, luck
    root = repo_root()
    if args.write:
        print("results/COMPARE.md " + ("written" if compare.write(root) else "unchanged"))
    else:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        print(compare.report(compare.rows(root), compare.timing(root), rule(root)["proof_trades"],
                             datetime.now(timezone.utc), luck.load(root)), end="")
    return 0


def _research_harvester(args) -> int:
    """The WebHarvester (docs/FREE_RESEARCH.md): sync = the Lab's half once; run = the agents' loop; status."""
    from .paths import data_dir, repo_root
    from .research import harvester as hv
    root = repo_root()
    work = Path(args.dir) if args.dir else hv.harvester_dir(root)
    if args.what == "run":
        if not Path("/.dockerenv").exists() and not args.on_host:   # on the PC an agent's shell reaches TradeLab
            print("the agents run only in their container (the harvester service: docker compose up -d harvester); "
                  "on this PC their shell could read TradeLab and .env. --on-host to run anyway.")
            return 2
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
        if args.once:
            print(hv.step(work))
            return 0
        hv.run_forever(work)
        return 0
    if args.what == "ping":                          # a hello to the free model through the harvester's own login
        if Path("/.dockerenv").exists():
            ok, line = hv.ping()
            print(line)
            return 0 if ok else 2
        cmd = ["docker", "compose", "exec", "-T", "harvester", "python", "-m", "tradelab.research.harvester", "ping"]
        try:
            return subprocess.run(cmd, cwd=root).returncode
        except OSError:
            print("no docker here; from anywhere: tradelab ops ask harvester_ping --wait")
            return 2
    if args.what == "rerun":                         # failed topics (or the named ones) run again, the limit wait ends
        ids = args.file or []
        if Path("/.dockerenv").exists():
            msg = hv.ask_rerun(work, ids)
            print(msg)
            return 0 if msg.startswith("asked") else 2
        cmd = ["docker", "compose", "exec", "-T", "harvester", "python", "-m", "tradelab.research.harvester", "rerun", *ids]
        try:
            return subprocess.run(cmd, cwd=root).returncode
        except OSError:
            print("no docker here; from anywhere: tradelab ops ask harvester_rerun --wait")
            return 2
    if args.what == "failures":                      # why attempts failed: counts per reason, the latest ones
        print(hv.failures(work))
        return 0
    if args.what == "sync":
        print(json.dumps(hv.sync(root, work, data_dir()), indent=1))
        return 0
    if args.what == "convert":                       # once (owner, 2026-10-09): the waiting reports -> draft files
        from .research import convert
        if args.again:                               # one job again: its ledger entry cleared, then queued
            ok = convert.again(root, work, data_dir(), args.again)
            print(f"convert {args.again}: " + ("queued again" if ok else "no such report or part in research/inbox/free/"))
            return 0 if ok else 2
        r = convert.prepare(root, work, data_dir())
        print(f"{len(r['queued'])} report(s) queued for the one-time converter in {work / convert.DIR}: "
              f"{', '.join(r['queued']) or '-'}")
        print("the harvester runs them first, before any topic (docker compose up -d harvester)")
        return 0
    if args.what == "check":                         # an inbox file by hand: its draft blocks validated
        if not args.file:
            print("usage: tradelab research harvester check research/inbox/free/<id>.md")
            return 2
        text = Path(args.file[0]).read_text(encoding="utf-8", errors="replace")
        print(hv.check_drafts(text, root) or "no draft blocks")
        return 0
    st = hv.read_state(work)
    print(f"WebHarvester: {work}")
    print(f"agent: {'running ' + st['running'] if st.get('running') else 'limited until ' + st['limited_until'] if st.get('limited_until') else 'idle'}")
    print(f"queue: {', '.join(sorted(q.stem for q in (work / 'queue').glob('*.md'))) or '-'}")
    for tid, s in sorted((st.get("topics") or {}).items()):
        print(f"  {tid}: {s.get('status')} ({s.get('model') or s.get('tries', 0)}) {s.get('last', '')}")
    if st.get("failure_counts"):
        print("failed attempts by reason: " + ", ".join(f"{k} {v}" for k, v in sorted(st["failure_counts"].items())))
        for r in (st.get("last_failures") or [])[-3:]:
            print(f"  last: {r['at']} {r['topic']} #{r['attempt']} {r['model']}: {r['reason']}")
    return 0


def _knowledge_check(args) -> int:
    """Every knowledge rule names its test, and sits where its test's state says (knowledge/README.md)."""
    from .knowledge import check
    from .paths import repo_root
    r = check(repo_root())
    labels = {"missing": "MISSING (fix now)", "prove": "PROVEN: move to worked.md's Proven",
              "fail": "FAILED: one line in failed.md, out of under_test.md", "stale": "PROVEN BUT ITS TEST FAILED",
              "build": "waiting for a test (PLAN.md)", "test": "under test (their tests' state)",
              "why": "IMPROVEMENT WITHOUT ITS WHY (the Lab drafted it: write the why and the lesson)"}
    for k, lab in labels.items():
        if r[k]:
            print(f"{lab}: {len(r[k])}")
            for x in r[k]:
                print(f"  {x}")
    if not any(r[k] for k in ("missing", "prove", "fail", "stale", "why")):
        print("knowledge: every rule is where its test says")
    return 1 if r["missing"] or r["stale"] else 0


def _knowledge_results(args) -> int:
    """Write every named test's current answer into its knowledge rules now (the research service does it every
    10 minutes)."""
    from .knowledge import sync_results
    from .paths import data_dir, repo_root
    done = sync_results(repo_root(), data_dir())
    print(f"knowledge: {len(done)} tests' answers written" if done else "knowledge: every result line is up to date")
    return 0


def _events(args) -> int:
    """tradelab events check | show | derive | add: the event calendar (config/events/, docs/EVENTS.md)."""
    from datetime import date

    from . import events as ev
    from . import eventscheck as evc
    from .paths import repo_root
    root = repo_root()
    years = [args.year] if getattr(args, "year", None) else None
    if args.action == "derive":
        todo = years or list(range(ev.FIRST_YEAR, date.today().year + 1))
        if not args.write:
            for y in todo:
                got = ev.derive_year(y)
                print(f"{y}: {len(got)} derived events")
                for e in got:
                    print(f"  {e.label}")
            print("nothing written (--write writes the derived kinds into config/events/<year>.yaml)")
            return 0
        for p in ev.derive_into_files(todo, root):
            print(f"written: {p.relative_to(root)}")
        return 0
    if args.action == "add":
        text = Path(args.file).read_text(encoding="utf-8", errors="replace") if args.file else sys.stdin.read()
        days, problems, path = evc.add(args.kind, args.year, text, args.source, args.time, root, args.force)
        print(f"{args.kind} {args.year}: {len(days)} dates read" + (f" ({days[0]} … {days[-1]})" if days else ""))
        for p in problems:
            print(f"  {p}")
        if path is None:
            print("nothing written: fix the paste, or --force when the schedule really is like that")
            return 2
        print(f"written: {path.relative_to(root)} (source: {args.source})")
        return 0
    if args.action == "show":
        missing = [y for y in (years or ev.known_years(root)) if not ev.year_file(y, root).exists()]
        if missing:
            print(f"no config/events/{missing[0]}.yaml (the years there: "
                  f"{', '.join(str(y) for y in ev.known_years(root)) or 'none'})")
            return 2
        try:
            cal = ev.load_calendar(years, root)
        except (OSError, ValueError) as exc:
            print(f"the calendar does not load: {exc}\nrun `tradelab events check`")
            return 2
        kinds = (args.kind,) if args.kind else None
        shown = [e for e in cal.events if kinds is None or e.kind in kinds]
        print(f"{len(shown)} events, {len(cal.years())} years ({', '.join(str(y) for y in cal.years())})")
        for e in shown[:args.limit]:
            print(f"  {e.label}")
        if len(shown) > args.limit:
            print(f"  … {len(shown) - args.limit} more (--limit)")
        return 0
    errors, notes, coverage = evc.check(years, root)
    for line in evc.coverage_table(coverage):
        print(line)
    for e in errors:
        print(f"ERROR {e}")
    for n in notes:
        print(f"note  {n}")
    print(f"events: {len(errors)} errors, {len(notes)} notes over {len(coverage)} years")
    return 2 if errors or (notes and args.strict) else 0


def _sizing(args) -> int:
    """tradelab sizing show | update: control/sizing.yaml (research/sizing.py)."""
    import yaml
    from .paths import repo_root
    from .research import sizing
    root = repo_root()
    if args.action == "update":
        doc = sizing.update(root, force=args.force)
        print("control/sizing.yaml written" if doc else "nothing to update (this month's is done, or no 10Y figures yet)")
    doc = sizing.load(root)
    print(yaml.safe_dump(doc, sort_keys=False) if doc else "no control/sizing.yaml yet")
    return 0


def _research_luck(args) -> int:
    """results/data/luck.csv (research/luck.py), shown as COMPARE.md's luck table; --write measures it on data/."""
    from .paths import data_dir, repo_root
    from .research import compare, luck
    root = repo_root()
    if args.write:
        print("results/data/luck.csv " + ("written" if luck.write(root, data_dir(), force=True) else "unchanged"))
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print("\n".join(compare.luck_section(luck.load(root), sorted(compare.versions(root)))).lstrip("\n"))
    return 0


def _risk(args) -> int:
    """tradelab risk: who loses together and how to size them (research/risk.py → results/RISK.md)."""
    from .paths import data_dir, repo_root
    from .research import risk
    root = repo_root()
    if args.write:
        print("results/RISK.md written" if risk.write(root, data_dir(), force=True) else "results/RISK.md unchanged")
    p = root / risk.MD
    print(p.read_text(encoding="utf-8") if p.exists() else "no results/RISK.md yet (the Lab writes it once a day)")
    return 0


def _book(args) -> int:
    """tradelab book: the book's map: daily R streams, who goes together over 10Y and in the bad years, the marginal
    test (research/book.py → results/BOOK.md, results/data/daily_r.csv)."""
    from .paths import data_dir, repo_root
    from .research import book
    root = repo_root()
    if args.write:
        print("results/BOOK.md written" if book.write(root, data_dir(), force=True) else "results/BOOK.md unchanged")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = root / book.MD
    print(p.read_text(encoding="utf-8") if p.exists() else "no results/BOOK.md yet (the Lab writes it once a day)")
    return 0


def _mood(args) -> int:
    """tradelab mood: is extreme fear a streak or a spike (K-mass-007): episodes of the mood index from
    results/data/sentiment.csv against random days and plain fear (research/mood.py)."""
    from .paths import repo_root
    from .research import mood
    rows = mood.read(repo_root() / mood.CSV, args.index)
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(mood.report(rows, args.index, args.enter, args.stay, args.recover, args.days), end="")
    return 0


def _archive(args) -> int:
    """Move what doesn't work to archive/ (src/tradelab/archive.py), bring it back, or list what the rules suggest."""
    from . import archive as ar
    from .paths import repo_root
    root = repo_root()
    try:
        if args.what == "suggest":
            s = ar.suggest(root)
            ar.record_watch(root, s)                 # research/archive_watch.json: when each went to the Inventor
            for kind, head in (("strategies", "strategies (archive)"), ("formations", "formations (archive)"),
                               ("watch", "watch (the Inventor's)"), ("watch_formations", "watch_formations"),
                               ("owner", "owner (trading on the demo: the owner decides)")):
                print(f"{head}:")
                for name, why in s[kind]:
                    print(f"  {name}: {why}")
            return 0
        if args.what == "auto":                      # what the Lab does by itself every 10 minutes
            r = ar.auto(root)
            for kind, name, why in r["archived"]:
                print(f"archived {kind} {name}: {why}")
            for kind, name, why in r["left"]:
                print(f"left {kind} {name}: {why}")
            print(f"{len(r['archived'])} archived; looks broken: "
                  f"{len(r['broken']['strategies']) + len(r['broken']['formations'])} (results/ARCHIVE.md)")
            return 0
        if args.what == "restore":
            moved = ar.restore(root, args.kind, args.name)
        elif args.what == "strategy":
            moved = ar.strategy(root, args.name, args.why)
        else:
            moved = ar.formation(root, args.name, args.why)
    except ar.ArchiveError as e:
        print(f"tradelab: {e}", file=sys.stderr)
        return 1
    print("moved: " + ", ".join(moved))
    return 0


def _research_topup(args) -> int:
    """The hourly top-up now, then the freshness of every symbol's cache."""
    from .paths import data_dir, repo_root
    from .research import topup
    from .research.worker import make_cache_factory
    root, data = repo_root(), data_dir()
    if not args.check:
        cache = make_cache_factory(root, data)()
        if cache is None:
            print("tradelab: no bar source: the Lab gets its bars through the Trader (TRADER_URL, TRADER_TOKEN)", file=sys.stderr)
            return 1
        print("top-up through the Trader:")
        try:
            res = topup.run(root, data, cache)
        except topup.Busy as e:
            print(f"tradelab: {e} (the research worker's, probably); try again in a minute", file=sys.stderr)
            return 1
        for s, r in res.items():
            print(f"  {s:<8} +{r['added']:>6} bars" + (f"   ! {r['error']}" if r["error"] else ""))
    fr = topup.check(root, data)
    for s, f in fr.items():
        print(f"  {s:<8} cache until {(f['until'] or '-')[:16].replace('T', ' ')} UTC"
              + (f"  ({f['lag_s'] / 3600:.1f} h behind)" if f["lag_s"] is not None else "") + ("  STALE" if f["stale"] else ""))
    return 0


# ======================================================================
# analyze  (Part 3)
# ======================================================================
def _analyze(args) -> int:
    from .analyzer import run
    from .paths import data_dir, repo_root
    from .sync.labdb import LabDB, db_url
    _logging()
    data = data_dir()
    got = run(repo_root(), LabDB(db_url(os.environ, data)).engine, kind="brief" if args.brief else "nightly", data=data)
    print(f"analyzer {got['kind']}: {got['trades']} trades, {got['open']} open, {got['flags']} flags, "
          f"NEEDS_ACTION {'yes' if got['needs_action'] else 'no'} ({got['duration_s']}s) -> results/{', results/'.join(got['written'])}")
    for w in got["why"]:
        print(f"  WHY {w}")
    return 0


def _analyze_worker(args) -> int:
    import signal
    import threading

    from .analyzer.service import worker
    from .paths import data_dir, repo_root
    _logging()
    stop = threading.Event()
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda *_: stop.set())
    from .codeversion import CodeWatch
    logging.getLogger("tradelab.analyzer").info("analyzer worker started")
    worker(repo_root(), data_dir(), os.environ, stop, watch=CodeWatch(repo_root(), data_dir(), "analyzer"))
    return 0


# ======================================================================
# dashboard
# ======================================================================
def _dashboard_serve(args) -> int:
    import uvicorn

    from tradelab.dashboard.settings import Settings

    settings = Settings.from_env()
    if reason := settings.unsafe_reason(args.host):
        print(f"tradelab dashboard: refusing to start. {reason}", file=sys.stderr)
        return 2
    if settings.auth == "login":
        from tradelab.dashboard.auth import Auth
        if not Auth(settings.auth_file).configured:
            print("tradelab dashboard: DASHBOARD_AUTH=login but no password is set. "
                  "Run: tradelab dashboard set-password", file=sys.stderr)
            return 2
    if args.reload:                                   # development: uvicorn reloads on every change itself
        uvicorn.run("tradelab.dashboard.app:app", host=args.host, port=args.port, reload=True,
                    proxy_headers=True, log_level="info")
        return 0
    import threading

    from .codeversion import CodeWatch, stop_on_new_code
    from .paths import data_dir
    server = uvicorn.Server(uvicorn.Config("tradelab.dashboard.app:app", host=args.host, port=args.port,
                                           proxy_headers=True, log_level="info"))
    watch = CodeWatch(settings.repo_root, data_dir(), "dashboard")    # new src/ on main: Docker restarts it
    threading.Thread(target=stop_on_new_code, args=(server, watch), name="code-watch", daemon=True).start()
    server.run()
    return 0


def _dashboard_set_password(args) -> int:
    from tradelab.dashboard.auth import write_credentials
    from tradelab.dashboard.settings import Settings

    settings = Settings.from_env()
    username = args.username or input("Username [admin]: ").strip() or "admin"
    if args.password_stdin:
        password = sys.stdin.readline().rstrip("\r\n")
    else:
        password = getpass.getpass("New password: ")
        if password != getpass.getpass("Repeat password: "):
            print("Passwords don't match.", file=sys.stderr)
            return 1
    if len(password) < 10:
        print("Use at least 10 characters.", file=sys.stderr)
        return 1
    write_credentials(settings.auth_file, username, password)
    print(f"Saved login for {username!r} to {settings.auth_file} (hashed with argon2). Existing sessions are logged out.")
    return 0


# ---------------- git (the Lab <-> GitHub) ----------------
def _git(args) -> int:
    from .gitsync import GitError, GitSettings, config, publish, pull, status
    from .paths import repo_root
    root, s = repo_root(), GitSettings.from_env()
    try:
        if args.action == "status":
            st = status(root, s, fetch=args.fetch)
            cfg = config(root)
            print(json.dumps({**st, **{k: cfg[k] for k in ("publish", "pull", "reload_code", "publish_paths")}}, indent=1))
        elif args.action == "publish":
            print(json.dumps(publish(root, args.message, config(root)["publish_paths"], s, push=not args.no_push), indent=1))
        else:
            print(json.dumps(pull(root, s, config(root)["publish_paths"]), indent=1))
    except GitError as e:
        print(f"tradelab git: {e}", file=sys.stderr)
        return 1
    return 0


# ---------------- partner messages (a simple inbox: docs/COMMUNICATION.md) ----------------
def _partner(args) -> int:
    from . import partner
    from .gitsync import GitError
    from .paths import repo_root
    root = repo_root()
    try:
        if args.action == "setup":
            r = partner.setup(root)
        elif args.action == "status":
            r = partner.status(root)
        elif args.action == "sync":
            r = partner.sync(root)
        elif args.action == "send":
            r = partner.send(root, args.name)
        elif args.action == "renumber":
            r = partner.renumber(root)
        else:
            r = partner.read(root, args.name)
    except (partner.PartnerError, GitError) as e:
        print(f"tradelab partner: {e}", file=sys.stderr)
        return 1
    print(json.dumps(r, indent=1, ensure_ascii=False))
    return 0


# ---------------- strategies ----------------
def _validate(args) -> int:
    import json

    from .broker.registry import broker_name
    from .paths import repo_root
    from .strategy.validate import validate_paths
    broker = args.broker or (broker_name() if args.broker_check else None)
    reports = validate_paths(args.paths or [str(repo_root() / "strategies")], broker=broker, run_python=args.run_python)
    if args.json:
        print(json.dumps([{"file": r.file, "strategy": r.strategy, "ok": r.ok,
                           "issues": [vars(i) for i in r.issues]} for r in reports], indent=1))
    else:
        for r in reports:
            print(f"{'OK  ' if r.ok else 'FAIL'} {r.strategy:28s} {r.file}")
            for i in r.issues:
                print(f"     {i}")
        bad = sum(not r.ok for r in reports)
        print(f"\n{len(reports)} file(s), {bad} with errors")
    return 1 if any(not r.ok for r in reports) else 0


def _strategy_invert(args) -> int:
    """I-012 / T-22: write strategies/<family>_inv/v1.tsf.yaml, validate it, count the flip in the ledger."""
    from .evidence import Ledger
    from .paths import data_dir, repo_root
    from .strategy.invert import InvertError, write
    try:
        p = write(repo_root(), args.parent, ledger=Ledger(data_dir()), drop_management=args.drop_management)
    except InvertError as e:
        print(f"refused: {e}")
        return 1
    judge = "against the parent's no_manage shadow" if args.drop_management else "through the decide tier"
    print(f"wrote {p} (validated; counted in the ledger as a variant tried of {args.parent.split('@')[0]}). "
          f"Next: backtest it as its own family and judge it {judge}.")
    return 0


def _strategy_params(args) -> int:
    """T-66: every param of a version: its value, role, range (declared or default) and whether it is tuned."""
    import re
    from .paths import repo_root
    from .strategy import params as P
    from .strategy.spec import SpecError, load
    root = repo_root()
    ref = args.strategy
    m = re.match(r"^([a-z0-9_]+)@v(\d+)$", ref)
    path = root / "strategies" / m[1] / f"v{m[2]}.tsf.yaml" if m else Path(ref)
    try:
        doc = load(path)
    except (OSError, SpecError) as e:
        print(f"can't read {path}: {e}")
        return 1
    print(f"{(doc.get('meta') or {}).get('id')}@v{(doc.get('meta') or {}).get('version')}  ({path})")
    print(P.format_table(doc, P.load_defaults(root)))
    return 0


def _ops(args) -> int:
    """`tradelab ops ask | show | clean` (opsask.py): the VPS Lab looked after through git, no ssh."""
    from . import opsask
    from .paths import repo_root
    root = repo_root()
    try:
        if args.action == "ask":
            return opsask.ask(root, args.kind, args.args, note=args.note, wait=args.wait)
        if args.action == "show":
            return opsask.show(root, args.id)
        return opsask.clean(root)
    except opsask.AskError as e:
        print(f"ops {args.action}: {e}")
        return 1


def _doctor(args) -> int:
    """`tradelab doctor` (doctor.py): KEEPER.md Task 1's health list from results/ on main, pass / fail."""
    from . import doctor
    from .paths import repo_root
    try:
        return doctor.main(repo_root(), fetch=not args.no_fetch, local=args.local, since=args.since)
    except ValueError as e:
        print(f"doctor: {e}")
        return 1


def _waiting(args) -> int:
    """`tradelab waiting` (research/waiting.py): every family not trading, its state, next action and last action."""
    from datetime import date
    from .paths import repo_root
    import yaml
    from .research import waiting as W
    root = repo_root()
    if args.action == "done":
        if not args.family or not args.what:
            print('waiting done: give the family and what you did: tradelab waiting done <family> "<what>"')
            return 1
        known = (yaml.safe_load((root / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}).get("families") or {}
        forms = {p.stem for d in ("formations", "formations/discovered") for p in (root / d).glob("*.yaml")}
        if args.family not in known and args.family not in forms:
            print(f"waiting done: {args.family} is neither a family in control/portfolio.yaml nor a formation")
            return 1
        W.record(root, args.family, args.what)
        print(f"waiting: {args.family} acted on today ({args.what}); commit {W.WAITING}")
        return 0
    every = W.rows(W.Local(root))
    rs = [r for r in every if r.due or r.last_day] if args.due else every
    rs = rs[:args.top] if args.top else rs
    print(W.render(rs, date.today(), every))
    return 2 if any(r.due for r in rs) else 0


def _todo(args) -> int:
    """`tradelab todo check` (todocheck.py): TODO.md's shape, exit 0 clean, 2 a problem."""
    from . import todocheck
    from .paths import repo_root
    return todocheck.main(repo_root())


def _check(args) -> int:
    """`tradelab check` (check.py): TODO.md's shape, PLAN.md's limits, stale WORKING slots, the Day plan's built files,
    the event calendar's errors."""
    from . import check
    from .paths import repo_root
    return check.main(repo_root())


def _plan(args) -> int:
    """`tradelab plan status` (planstatus.py): the Day plan's files built and answered, exit 0 parsed, 2 not."""
    from . import planstatus
    from .paths import repo_root
    return planstatus.main(repo_root())


# ======================================================================
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="tradelab")
    sub = parser.add_subparsers(dest="command", required=True)

    gi = sub.add_parser("git", help="the Lab's GitHub link: status, publish results/, pull control/").add_subparsers(
        dest="action", required=True)
    p = gi.add_parser("status", help="branch, ahead/behind, token set?, publish/pull switches")
    p.add_argument("--fetch", action="store_true", help="ask GitHub first (needs credentials)")
    p.set_defaults(fn=_git)
    p = gi.add_parser("publish", help="commit results/ if it changed, then push")
    p.add_argument("-m", "--message")
    p.add_argument("--no-push", action="store_true", help="commit only")
    p.set_defaults(fn=_git)
    gi.add_parser("pull", help="git pull --ff-only").set_defaults(fn=_git)

    op = sub.add_parser("ops", help="look after the VPS Lab from anywhere through git: ops files (docs/VPS.md)"
                        ).add_subparsers(dest="action", required=True)
    p = op.add_parser("ask", help="write control/ops/<id>.yaml, push it, (--wait) print the VPS's answer")
    p.add_argument("kind", help="pytest research_status trader_status logs du compose_ps stats restart "
                                "research_sleep research_wake git_status env_keys bundle")
    p.add_argument("args", nargs="*", metavar="KEY=VALUE", help="e.g. service=research lines=80")
    p.add_argument("--note", help="a line for whoever reads the answer")
    p.add_argument("--wait", action="store_true", help="wait for the answer (25 min at most)")
    p.set_defaults(fn=_ops)
    p = op.add_parser("show", help="the answer to one ops file")
    p.add_argument("id")
    p.set_defaults(fn=_ops)
    op.add_parser("clean", help="delete the answered ops files and their answers (one commit)").set_defaults(fn=_ops)
    p = sub.add_parser("doctor", help="the VPS's health from results/ on main: KEEPER.md Task 1's list, pass / fail "
                                      "(exit 0 all pass, 2 a fail)")
    p.add_argument("--since", help="look for Trader gaps, errors and ops answers since: 8h, 2d or an ISO time (default 24h)")
    p.add_argument("--no-fetch", action="store_true", help="don't fetch main first")
    p.add_argument("--local", action="store_true", help="read the working tree, not origin/main")
    p.set_defaults(fn=_doctor)

    p = sub.add_parser("waiting", help="the 3-day rule: every strategy and formation not trading, its state, next action "
                                       "and last action; DUE after 3 days without one (exit 2 when one is due)")
    p.add_argument("action", choices=("show", "done"), nargs="?", default="show")
    p.add_argument("family", nargs="?", help="done: the family or the formation id")
    p.add_argument("what", nargs="?", help="done: what you did, one line")
    p.add_argument("--due", action="store_true", help="show: only those over the 3-day limit or on their last day")
    p.add_argument("--top", type=int, help="show: only the N longest without an action")
    p.set_defaults(fn=_waiting)

    pt = sub.add_parser("todo", help="TODO.md's shape: sections once and in order, no task id twice, slot headings, "
                                     "History at most 10 lines newest first").add_subparsers(dest="action", required=True)
    pt.add_parser("check", help="list each problem (exit 0 clean, 2 a problem)").set_defaults(fn=_todo)

    sub.add_parser("check", help="the check before every commit: TODO.md's shape, PLAN.md's limits, stale WORKING slots, "
                   "the Day plan's built files, the event calendar (exit 0 all pass, 2 any fail)").set_defaults(fn=_check)

    pp = sub.add_parser("plan", help="PLAN.md's Day plan: each bet's files built and answered, Sent against git"
                        ).add_subparsers(dest="action", required=True)
    pp.add_parser("status", help="one table per bet (exit 0 the plan parses, 2 it doesn't)").set_defaults(fn=_plan)

    pa = sub.add_parser("partner", help="partner messages: a simple inbox (docs/COMMUNICATION.md)").add_subparsers(
        dest="action", required=True)
    pa.add_parser("status", help="the open draft (and its secret scan), their unread messages, the next free number"
                  ).set_defaults(fn=_partner)
    pa.add_parser("setup", help="once per PC: the mailbox's git data in data/partner/mailbox.git, its files in "
                               "Z_Communication/").set_defaults(fn=_partner)
    pa.add_parser("sync", help="pull the mailbox: their new messages land in Z_Communication/").set_defaults(fn=_partner)
    p = pa.add_parser("send", help='ONLY after the owner said "send": push the draft into the mailbox')
    p.add_argument("name", nargs="?", help="the draft (default: the one DRAFT - TL-<n>.md in the root)")
    p.set_defaults(fn=_partner)
    pa.add_parser("renumber", help="once: the old running ids (TL-M001, TB-M002 ...) to one count per side (TL-1, TB-1 ...), "
                                   "files and header ids, pushed").set_defaults(fn=_partner)
    p = pa.add_parser("read", help="mark one of their messages read (NEW-x -> x-READ), push the rename")
    p.add_argument("name", nargs="?", help="TB-<n> (default: the one unread message)")
    p.set_defaults(fn=_partner)

    p = sub.add_parser("validate", help="check strategy files (default: the whole strategies/ library)")
    p.add_argument("paths", nargs="*", help="files or folders (strategies/_inbox/ only when named)")
    p.add_argument("--broker", help="symbols must be mapped for this broker profile")
    p.add_argument("--broker-check", action="store_true", help="use the main broker (BROKER in .env)")
    p.add_argument("--run-python", action="store_true",
                   help="also run files with a python: block (only after you've reviewed the code)")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=_validate)

    sg = sub.add_parser("strategy", help="strategy files: invert a clear loser (I-012), list the params (T-66)").add_subparsers(
        dest="action", required=True)
    p = sg.add_parser("invert", help="write <family>_inv/v1: the opposite trade on the same signals (stop and target "
                                      "swapped), validated, counted in the ledger")
    p.add_argument("parent", help="family@vN")
    p.add_argument("--drop-management", action="store_true",
                   help="drop break-even / trailing / manage rules (no clean mirror); judged on the no_manage shadow")
    p.set_defaults(fn=_strategy_invert)
    p = sg.add_parser("params", help="every param: value, role (stop, target, entry, filter, exit, time), the range "
                                      "the evolver may search (declared or default) and the constraints")
    p.add_argument("strategy", help="family@vN or a .tsf.yaml path")
    p.set_defaults(fn=_strategy_params)

    br = sub.add_parser("broker", help="broker connection: accounts, login, checks").add_subparsers(dest="action", required=True)
    br.add_parser("list", help="profiles, which are configured, main / backup").set_defaults(fn=_broker_list)
    p = br.add_parser("accounts", help="every account behind the token, with the IDs for .env")
    p.add_argument("name", nargs="?")
    p.set_defaults(fn=_broker_accounts)
    p = br.add_parser("login", help="OAuth helper: prints the link, saves the tokens")
    p.add_argument("name", nargs="?")
    p.add_argument("--redirect-uri", default="http://localhost:5055/callback")
    p.set_defaults(fn=_broker_login)
    p = br.add_parser("check", help="connect, account, one quote, latency")
    p.add_argument("name", nargs="?")
    p.add_argument("--symbol")
    p.set_defaults(fn=_broker_check)
    p = br.add_parser("symbols", help="does every profile symbol exist at the broker?")
    p.add_argument("name", nargs="?")
    p.add_argument("--fix", action="store_true", help="write single-candidate fixes into the profile")
    p.set_defaults(fn=_broker_symbols)
    p = br.add_parser("use", help="switch the main broker (BROKER in .env)")
    p.add_argument("name")
    p.add_argument("--yes", action="store_true")
    p.set_defaults(fn=_broker_use)
    p = br.add_parser("fake-server", help="a fake cTrader server for trying things without keys")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=5036)
    p.set_defaults(fn=_broker_fake)

    sp = sub.add_parser("spreads", help="the spread logger: IC Markets and Pepperstone EU measured (read only)"
                        ).add_subparsers(dest="action", required=True)
    p = sp.add_parser("log", help="sample both brokers' prices every minute, read through the Trader's login")
    p.add_argument("--own-pair", action="store_true", help="log in with SPREADS_CTRADER_* instead (a second Open API app)")
    p.add_argument("--minutes", type=int, help="stop after this many samples (default: run until stopped)")
    p.set_defaults(fn=_spreads_log)
    for act, txt in (("on", "switch the Trader's live quotes on (the logger reads them)"),
                     ("off", "switch them off: the Trader drops the subscriptions and the second connection")):
        sp.add_parser(act, help=txt).set_defaults(fn=_spreads_switch)
    p = sp.add_parser("summary", help="rewrite results/brokers/spreads.csv and SPREADS.md from the samples now")
    p.add_argument("--days", type=int, default=14)
    p.set_defaults(fn=_spreads_summary)

    tr = sub.add_parser("trader", help="the Trader: serve it, or control it from the Lab").add_subparsers(dest="action", required=True)
    p = tr.add_parser("serve", help="run the Trader (its container's command)")
    p.add_argument("--host", default=os.environ.get("TRADER_HOST", "127.0.0.1"))
    p.add_argument("--port", type=int, default=int(os.environ.get("TRADER_PORT", "8787")))
    p.set_defaults(fn=_trader_serve)
    tr.add_parser("status", help="online?, positions, trades not yet collected, bundle").set_defaults(fn=_trader_status)
    p = tr.add_parser("pull", help="download, store and acknowledge now")
    p.add_argument("--backup", action="store_true", help="from the backup Trader")
    p.set_defaults(fn=_trader_pull)
    p = tr.add_parser("push-config", help="send the settings bundle now")
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=_trader_push)
    for name, text in (("standby", "stop opening new trades (open positions stay managed)"), ("resume", "open trades again")):
        p = tr.add_parser(name, help=text)
        p.add_argument("--backup", action="store_true", help="the backup Trader instead of the active one")
        p.add_argument("--reason")
        p.set_defaults(fn=_trader_mode)
    for name, fn, text in (("takeover", _trader_takeover, "the PC's backup Trader starts trading (VPS down)"),
                           ("handback", _trader_handback, "the primary (VPS) Trader trades again")):
        p = tr.add_parser(name, help=text)
        p.add_argument("--yes", action="store_true")
        p.set_defaults(fn=fn)

    p = tr.add_parser("repair-trades", help="rebuild closed trades from the broker's deals; a dry run unless --write (I-014)")
    p.add_argument("--trader", default="primary", choices=("primary", "backup"), help="the Trader that asks the broker")
    p.add_argument("--since", help="only trades closed on or after this day (YYYY-MM-DD)")
    p.add_argument("--write", action="store_true", help="correct the rows that differ (backup first)")
    p.set_defaults(fn=_trader_repair)

    sy = sub.add_parser("sync", help="the Lab's link to the Trader").add_subparsers(dest="action", required=True)
    sy.add_parser("worker", help="the lab-sync loop (docker compose runs it)").set_defaults(fn=_sync_worker)

    rs = sub.add_parser("research", help="research mode and backfill (the Lab)").add_subparsers(dest="action", required=True)
    rs.add_parser("status", help="ON/OFF, why, next change, current job").set_defaults(fn=_research_status)
    for name, text in (("on", "start now"), ("off", "pause")):
        p = rs.add_parser(name, help=text)
        g = p.add_mutually_exclusive_group()
        g.add_argument("--for", dest="for_", metavar="DURATION", help="e.g. 2h, 90m, 1d")
        g.add_argument("--until", metavar="HH:MM", help="local time (the config's timezone)")
        p.set_defaults(fn=_research_onoff, action=name)
    rs.add_parser("auto", help="follow the schedule again").set_defaults(fn=_research_auto)
    p = rs.add_parser("add", help="add a recurring (--days) or one-off (--date) window")
    p.add_argument("--days", help="mon-fri | sat,sun | all")
    p.add_argument("--date", help="today | tomorrow | YYYY-MM-DD")
    p.add_argument("--start", required=True)
    p.add_argument("--end", required=True)
    p.add_argument("--state", choices=["on", "off"], help="default: the opposite of `default`")
    p.set_defaults(fn=_research_add)
    rs.add_parser("list", help="the windows").set_defaults(fn=_research_list)
    p = rs.add_parser("remove", help="remove a window by id")
    p.add_argument("id")
    p.set_defaults(fn=_research_remove)
    p = rs.add_parser("default", help="outside windows: on or off")
    p.add_argument("value", choices=["on", "off"])
    p.set_defaults(fn=_research_default)
    p = rs.add_parser("backfill", help="coverage grid and queue")
    p.add_argument("--next", metavar="STRATEGY@vN", help="move this version to the front")
    p.set_defaults(fn=_research_backfill)
    p = rs.add_parser("holdout", help="final check of a version on the sealed last 6 months (recorded)")
    p.add_argument("version", metavar="STRATEGY@vN")
    p.add_argument("--yes", action="store_true", help="really open it")
    p.set_defaults(fn=_research_holdout)
    rs.add_parser("worker", help="the research loop (docker compose runs it)").set_defaults(fn=_research_worker)
    rs.add_parser("helper", help="the PC helper: lend this PC's cores to the VPS Lab (the helper service)").set_defaults(
        fn=_research_helper)
    p = rs.add_parser("full", help="Full power on the PC helper: all its cores, no back-off (1-12 h)")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--for", dest="for_", metavar="DURATION", help="e.g. 3h (1-12 h)")
    g.add_argument("--off", action="store_true", help="end it now")
    p.set_defaults(fn=_research_full)
    p = rs.add_parser("sleep", help="this PC's helper sleeps: its tasks go back to the VPS, which keeps researching")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--for", dest="for_", metavar="DURATION", help="e.g. 3h")
    g.add_argument("--on", action="store_true", help="until woken")
    g.add_argument("--wake", action="store_true", help="end it now")
    p.set_defaults(fn=_research_sleep)
    p = rs.add_parser("candidates", help="versions profitable in every backfill period (the Lab tests them itself)")
    p.add_argument("--write", action="store_true", help="write their missing placebo and cost-stress jobs now")
    p.add_argument("--switch", action="store_true", help="apply 'a better version replaces the older one' now (the Lab does it by itself)")
    p.set_defaults(fn=_research_candidates)
    p = rs.add_parser("discover", help="the formation-discovery scans (control/discover.yaml): their state, or --run one now")
    p.add_argument("--run", action="store_true", help="run the due scans (or --symbol/--tf) in this shell; the Lab runs them by itself")
    p.add_argument("--symbol")
    p.add_argument("--tf")
    p.set_defaults(fn=_research_discover)
    p = rs.add_parser("since", help="results/SINCE.md: what changed since the Executor's and the Inventor's last run")
    p.add_argument("--write", action="store_true", help="write results/SINCE.md (the Lab does it every few minutes)")
    p.set_defaults(fn=_research_since)
    p = rs.add_parser("compare", help="results/COMPARE.md: each trading version and candidate against holding its "
                                      "symbol (long-only) and its random entries")
    p.add_argument("--write", action="store_true", help="write results/COMPARE.md (the Lab does it every 10 minutes)")
    p.set_defaults(fn=_research_compare)
    p = rs.add_parser("luck", help="results/data/luck.csv: would the best of every version we tried reach each trading "
                                   "version and candidate by luck (Deflated Sharpe, Reality Check)")
    p.add_argument("--write", action="store_true", help="measure it now on this machine's data/ (the Lab does it daily)")
    p.set_defaults(fn=_research_luck)
    p = rs.add_parser("sources", help="which idea sources (free agents, Inventor, formations ...) give families that "
                                      "hold up over 10Y, and how many are on the demo")
    p.set_defaults(fn=_research_sources)
    p = rs.add_parser("harvester", help="the free research agents (WebHarvester): status | sync | run | check <inbox file> "
                                        "| failures (why attempts failed, per reason) | convert (once: the waiting reports into draft files) | ping (does the free model answer?) | rerun [id ...] (the failed topics, or the named ones, run again)")
    p.add_argument("what", choices=("status", "sync", "run", "check", "convert", "ping", "rerun", "failures"), nargs="?", default="status")
    p.add_argument("file", nargs="*", help="check: an inbox file (research/inbox/free/<id>.md); rerun: topic ids (none = every failed one)")
    p.add_argument("--again", metavar="ID", help="convert: run one job again (a report id, or <id>__<k> for a catalogue part)")
    p.add_argument("--on-host", action="store_true", help="run: allow it outside the harvester container")
    p.add_argument("--dir", help="the WebHarvester repo (default: next to this repo, /harvester in a container)")
    p.add_argument("--once", action="store_true", help="run: one topic, then stop")
    p.set_defaults(fn=_research_harvester)
    kn = sub.add_parser("knowledge", help="the knowledge rules (under_test.md, worked.md) and their tests").add_subparsers(dest="action", required=True)
    kn.add_parser("check", help="every rule names its test; what to move to Proven or failed.md").set_defaults(fn=_knowledge_check)
    kn.add_parser("results", help="write every named test's current answer into its rules").set_defaults(fn=_knowledge_results)
    from .events import KINDS as _EVENT_KINDS
    evp = sub.add_parser("events", help="the event calendar (config/events/): the scheduled events we trade or "
                                        "avoid (docs/EVENTS.md)").add_subparsers(dest="action", required=True)
    p = evp.add_parser("check", help="every year's file: errors (a wrong file) and notes (unusual or not yet entered)")
    p.add_argument("--year", type=int, help="one year (default: every file)")
    p.add_argument("--strict", action="store_true", help="fail on the notes too (a year must be fully entered)")
    p.set_defaults(fn=_events)
    p = evp.add_parser("show", help="the events themselves")
    p.add_argument("--year", type=int)
    p.add_argument("--kind", choices=sorted(_EVENT_KINDS))
    p.add_argument("--limit", type=int, default=40)
    p.set_defaults(fn=_events)
    p = evp.add_parser("derive", help="the rule-written kinds (US holidays and half days, the expiries): print, "
                                      "or --write them into config/events/<year>.yaml")
    p.add_argument("--year", type=int, help="one year (default: 2016 to this year)")
    p.add_argument("--write", action="store_true")
    p.set_defaults(fn=_events)
    p = evp.add_parser("add", help="enter one kind's dates for one year from the text of its official schedule "
                                   "(--file, or on stdin)")
    p.add_argument("--kind", required=True, choices=sorted(_EVENT_KINDS))
    p.add_argument("--year", type=int, required=True)
    p.add_argument("--source", required=True, help="the URL of the official schedule the dates come from")
    p.add_argument("--file", help="the saved page or paste (default: stdin)")
    p.add_argument("--time", help="the published local time HH:MM (needed where it varies: ECB, BOJ)")
    p.add_argument("--force", action="store_true", help="write although the dates look unusual")
    p.set_defaults(fn=_events)
    sz = sub.add_parser("sizing", help="equal-swing sizing: each family's risk multiplier (control/sizing.yaml)")
    sz.add_argument("action", choices=("show", "update"), nargs="?", default="show")
    sz.add_argument("--force", action="store_true", help="update: recompute even if this month's is done")
    sz.set_defaults(fn=_sizing)
    rk = sub.add_parser("risk", help="the risk book: which strategies are one bet, and how to size them (results/RISK.md)")
    rk.add_argument("--write", action="store_true", help="recompute from data/research/backfill/ (the Lab's data)")
    rk.set_defaults(fn=_risk)
    bo = sub.add_parser("book", help="the book's map: daily R streams, who goes together over 10Y and in the bad years, "
                                     "who raises the demo book (results/BOOK.md)")
    bo.add_argument("--write", action="store_true", help="recompute now from the Lab's data (the Lab does it daily)")
    bo.set_defaults(fn=_book)
    md = sub.add_parser("mood", help="the mood's history: how long extreme fear lasts, against random days "
                                     "(results/data/sentiment.csv)")
    md.add_argument("--index", choices=("fear_greed", "crypto"), default="fear_greed")
    md.add_argument("--enter", type=float, default=25.0, help="an episode: the first close under this")
    md.add_argument("--stay", type=float, default=40.0, help="count the closes still under this")
    md.add_argument("--recover", type=float, default=50.0, help="count the closes until back above this")
    md.add_argument("--days", type=int, default=5, help="the share of episodes under --stay at least this long")
    md.set_defaults(fn=_mood)
    ar = sub.add_parser("archive", help="move a failed strategy / formation and its reports to archive/")
    a = ar.add_subparsers(dest="what", required=True)
    for kind in ("strategy", "formation"):
        q = a.add_parser(kind, help=f"archive a {kind}")
        q.add_argument("name")
        q.add_argument("--why", required=True, help="one line: the numbers behind it")
        q.set_defaults(fn=_archive)
    q = a.add_parser("restore", help="bring one back")
    q.add_argument("kind", choices=("strategy", "formation"))
    q.add_argument("name")
    q.set_defaults(fn=_archive)
    a.add_parser("suggest", help="what the rules say should go").set_defaults(fn=_archive)
    a.add_parser("auto", help="archive what the rules list (the Lab does this by itself)").set_defaults(fn=_archive)
    # T-07
    p = rs.add_parser("backtest", help="backtest one track over a period (never the holdout)")
    p.add_argument("file")
    p.add_argument("--symbol", required=True)
    p.add_argument("--tf", required=True)
    p.add_argument("--from", dest="from_", required=True, metavar="YYYY-MM-DD")
    p.add_argument("--to", required=True, metavar="YYYY-MM-DD", help="exclusive")
    p.add_argument("--json", action="store_true", help="the whole summary as JSON")
    p.set_defaults(fn=_research_backtest)
    rs.add_parser("jobs", help="the research jobs in control/jobs/ and their state").set_defaults(fn=_research_jobs)
    p = rs.add_parser("job", help="run one research job now (answer: results/jobs/<id>.md)")
    p.add_argument("id")
    p.set_defaults(fn=_research_job)
    p = rs.add_parser("topup", help="fetch the missing M1 minutes up to now, then show how current the cache is")
    p.add_argument("--check", action="store_true", help="only the freshness check, no download")
    p.set_defaults(fn=_research_topup)

    dash = sub.add_parser("dashboard", help="web panel (http://localhost:7777)")
    dash.add_argument("action", nargs="?", choices=["serve", "set-password"], default="serve")
    dash.add_argument("--host", default="127.0.0.1", help="bind address (default 127.0.0.1; Docker uses 0.0.0.0)")
    dash.add_argument("--port", type=int, default=7777)
    dash.add_argument("--reload", action="store_true", help="restart on code changes (development)")
    dash.add_argument("--username", help="set-password: login name (default: ask, 'admin')")
    dash.add_argument("--password-stdin", action="store_true", help="set-password: read the password from stdin")
    dash.set_defaults(fn=lambda a: _dashboard_set_password(a) if a.action == "set-password" else _dashboard_serve(a))

    la = sub.add_parser("lab-api", help="the VPS Lab's token-protected API for the PC's panel (LAB_TOKEN; docs/VPS.md)")
    la.add_argument("--host", default="127.0.0.1", help="bind address (Docker uses 0.0.0.0; the compose file publishes it on LAB_API_BIND)")
    la.add_argument("--port", type=int, default=7778)
    la.set_defaults(fn=lambda a: __import__("tradelab.labapi", fromlist=["serve"]).serve(a.host, a.port))

    vp = sub.add_parser("vps", help="the VPS Lab from the PC, through the lab-api (docs/VPS.md)")
    vps_sub = vp.add_subparsers(dest="vps_cmd", required=True)
    vpl = vps_sub.add_parser("pull", help="the VPS pulls main now (after a push), instead of within 5 minutes")
    vpl.add_argument("--wait", type=float, default=90, help="seconds to wait for its answer (default 90)")
    vpl.set_defaults(fn=_vps_pull)

    bp = sub.add_parser("bars", help="the PC's bar copy from the VPS's cache (docs/VPS.md)")
    bars_sub = bp.add_subparsers(dest="bars_cmd", required=True)
    bpl = bars_sub.add_parser("pull", help="download every missing bar month from the VPS (never the broker)")
    bpl.add_argument("--symbols", nargs="*", help="default: every symbol in control/symbols.yaml")
    bpl.add_argument("--since", default="2016-01-01", help="first day to fill (default 2016-01-01)")
    bpl.set_defaults(fn=_bars_pull)

    # Part 3: the analyzer
    an = sub.add_parser("analyze", help="the analyzer: journal -> results/ reports and the panel's tables")
    an.add_argument("action", nargs="?", choices=["run", "worker"], default="run",
                    help="run once now (default), or the scheduled service (docker compose runs it)")
    an.add_argument("--brief", action="store_true", help="only BRIEF.md and the panel's tables (the 4-hourly run)")
    an.set_defaults(fn=lambda a: _analyze_worker(a) if a.action == "worker" else _analyze(a))
    return parser


# ---------------- the Lab is the VPS (owner, 2026-10-11; T-103) ----------------
# On a PC that points at the VPS (LAB_MODE is not vps, LAB_VPS_HOST / LAB_URL set), the Lab's state lives on the VPS:
# these commands read and write it through the lab-api (the panel's own path), and the ones that must run beside the
# Lab's files say so instead of answering from the PC's empty data/.
VPS_REMOTE = {("research", "status"), ("research", "on"), ("research", "off"), ("research", "auto"),
              ("research", "backfill"), ("trader", "status")}
VPS_ONLY = {("research", a): f"tradelab research {a}" for a in (
    "jobs", "job", "holdout", "topup", "worker", "list", "add", "remove", "default", "candidates", "since")}
VPS_ONLY.update({("trader", a): f"tradelab trader {a}" for a in ("pull", "push-config", "standby", "resume")})
OPS_HINT = {"research jobs": "research_status", "research since": "research_status", "trader pull": "trader_status",
            "trader push-config": "bundle"}


def _lab_elsewhere() -> str | None:
    """The lab-api's URL when the Lab is another machine (the VPS), None when this machine is the Lab."""
    from .dashboard.settings import lab_url_from_env
    from .research.resources import mode as lab_mode
    if lab_mode(os.environ) == "vps":
        return None
    return lab_url_from_env()


def _on_vps(args, url: str) -> int | None:
    """Run a Lab-state command against the VPS, or say where it runs. None: not one of those commands."""
    key = (args.command, getattr(args, "action", None))
    if key in VPS_ONLY:
        cmd = VPS_ONLY[key]
        hint = OPS_HINT.get(cmd.removeprefix("tradelab "))
        print(f"This runs on the VPS, where the Lab and its data are (this PC's data/ is not the Lab's):\n"
              f"  ssh vps1 'cd /opt/tradelab/TradeLab && docker compose exec research {cmd} ...'"
              + (f"\n  or from anywhere: tradelab ops ask {hint} --wait" if hint else "")
              + "\n  (TRADELAB_LOCAL=1 runs it here anyway, on this PC's files.)")
        return 2
    if key not in VPS_REMOTE:
        return None
    from .dashboard.remote import LabClient, LabUnreachable
    client = LabClient(url, os.environ.get("LAB_TOKEN", ""))
    try:
        if key == ("trader", "status"):
            s = client.call("trader_summary")
            print(f"(the VPS's view, through the lab-api at {url})")
            for role, t in (s.get("traders") or {}).items():
                _print_trader(role, t, s.get("active", "primary"))
            return 0
        if key == ("research", "backfill"):
            if args.next:
                client.call("prioritize", args.next)
                print(f"{args.next} moved to the front of the VPS's backfill queue.")
            g = client.call("backfill_grid")
            print(f"VPS backfill: {g['cells']} cells: " + ", ".join(f"{k} {v}" for k, v in sorted(g["totals"].items())))
            return 0
        if key[1] in ("on", "off", "auto"):
            if key[1] == "auto":
                client.call("research_op", "override_clear")
            else:
                until = getattr(args, "for_", None) and f"{args.for_}"
                client.call("research_op", "override", state=key[1], duration=until or "",
                            until=getattr(args, "until", None) or "")
        d = client.call("research_data")
        st, w = d["state"], d.get("worker") or {}
        print(f"VPS research {'ON' if st.get('on') else 'OFF'}: {st.get('reason')}  (through the lab-api at {url})")
        if st.get("next_change_local"):
            print(f"  next change: {st['next_change_local']}")
        for c in w.get("cores") or []:
            if isinstance(c, dict) and c.get("now"):
                job = c["now"]
                p = "" if job.get("progress") is None else f" ({job['progress'] * 100:.0f}%)"
                who = "PC" if c.get("pc") else "core"
                print(f"  {who} {c['n']}: {job['title']}{p}")
        h = w.get("helper") or {}
        if h:
            print(f"  PC helper: {'online' if h.get('online') else 'offline'}, mode {h.get('mode')}, "
                  f"{h.get('cores')} cores, {h.get('running')} running")
        if w.get("updated_at"):
            print(f"  worker updated {w['updated_at']}")
        return 0
    except LabUnreachable as e:
        print(f"The Lab is the VPS and its lab-api didn't answer: {e}\n  from anywhere: tradelab ops ask "
              f"{'trader_status' if key[0] == 'trader' else 'research_status'} --wait")
        return 1


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    args = build_parser().parse_args(argv)
    if args.command != "dashboard":              # the panel reads only its own switches from the environment
        _load_dotenv()
    try:
        if not os.environ.get("TRADELAB_LOCAL") and (url := _lab_elsewhere()):
            out = _on_vps(args, url)
            if out is not None:
                return out
        return args.fn(args)
    except KeyboardInterrupt:
        return 130
    except Exception as e:
        from .broker.base import BrokerError
        from .research.config import ConfigError
        from .sync.client import TraderError, TraderUnreachable
        from .sync.lab import SyncError
        if isinstance(e, (BrokerError, ConfigError, TraderError, TraderUnreachable, SyncError)):
            print(f"tradelab: {e}", file=sys.stderr)
            return 1
        raise


if __name__ == "__main__":
    sys.exit(main())
