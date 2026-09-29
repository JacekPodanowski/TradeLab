# Reports: compact, grouped, easy to diagnose

Reports are produced automatically by the **analyzer** layer from the cleaned journal. The bot commits them to `results/` in the repo: `BRIEF.md` **every 4 hours**, and everything else every night. They are written for **two readers**: the Manager (few tokens, no hunting) and you (the same data as charts on the web panel at `localhost:7777`).

Rules every report follows:

1. **Read order is fixed:** `BRIEF.md` → (only if needed) `SUMMARY.md` → `REVIEW.md` → `HEALTH.md` → `families/<x>.md` → `data/*.csv`. Each file stands alone. Deeper files are opened only when needed.
2. **Tables, not prose.** Column sets stay the same over time, so reports from two weeks can be compared line by line.
3. **Only exceptions are listed.** Things that are fine aren't mentioned. Errors are **grouped by type with counts**, not listed line by line.
4. **Numbers are rounded** (R to 2 decimals, % to whole numbers). Times are UTC. The legend appears once at the top.
5. **Codes, not sentences:** `W-SLIP`, `E-GAP`, etc. (table below).
6. **Size budget:** BRIEF ≤ 60 lines, SUMMARY ≤ 120 lines, each family file ≤ 80 lines. The analyzer's tests fail if a report goes over budget.
7. **Deltas over totals** in the BRIEF: what changed in the last 4 hours, plus only the top and bottom few. Unchanged things aren't repeated.
8. **Pointers, not copies.** When something needs a closer look, the BRIEF points to the exact file and section instead of pasting it.

## From journal to reports

```
journal (raw) ──► CLEAN ──────────► METRICS ─────────► FINDINGS ─────────► REPORT + CHARTS
                  - dedupe          - per variant:     - segments          - SUMMARY.md (≤120 lines)
                  - drop test/      N, WR, E(R), PF,     (hour, symbol,    - REVIEW.md (decisions only)
                    manual trades   DD, CI, E30,         regime, filters)  - families/*.md
                  - mark offline    cost in R          - MFE/MAE issues    - charts/*.png
                    closes          - per family,      - significance      - data/*.csv
                  - fix R when      symbol, day          + multiple-test
                    lot rounding                         correction
                    changed risk
                  - flag outliers
```

## Layout

```
results/
├── BRIEF.md              every 4h: the ONLY file a quick agent review reads
├── SUMMARY.md            nightly: leaderboard + flags + evolution + account
├── REVIEW.md             only the things that need a decision (agent or you)
├── HEALTH.md             uptime, sleep gaps, reconnects, errors grouped
├── families/
│   └── london_breakout.md   lineage, variant comparison, best/worst segments, MFE/MAE, skips
├── charts/               equity curves in R, heatmaps (PNG, dark theme)
├── jobs/<job-id>.md      answers to research jobs from control/jobs/
├── data/
│   ├── trades.csv        one row per trade, compact columns (for deep dives)
│   ├── variants.csv
│   └── findings.csv
└── history/
    └── 2026-W40/         weekly frozen copy
```

## BRIEF.md (every 4 hours, for the Manager)

The quick-review input. It is written at 03:45, 07:45 … 23:45 UTC, before the gate decides whether to wake the Manager, and replaced each time; the previous one moves to `history/brief/`. It has fixed line prefixes and no legend (the legend is the Codes section below, which the Manager knows). Tracks are written `variant SYMBOL@TF`.

```markdown
# BRIEF 2026-09-28T16:00Z | window 12:00→16:00 | DEMO
STATUS  ok | eq 101,240 (+0.24%) | open 6 pos, risk 0.6% | kill-DD 1.8/30%
NEEDS_ACTION no
Δ4h     trades 9 | R +2.4 | W/L 5/4 | cost 0.05R/tr
BEST    index_orb@v2 NAS100@M5 +2.1 | london_breakout_au@v1 XAUUSD@M15 +1.0
WORST   vwap_reversion@v1 US30@M5 -1.0 | ema_pullback@v1 EURUSD@M30 -0.9
NEAR    rsi2_reversion@v1 RETIRE ~3tr | london_breakout_au@v1 HANDOVER XAUUSD ~2tr
TF      best today M15 +1.8 | worst M5 -0.4
FLAGS   new - | open RETIRE?:rsi2_reversion@v1, W-SLIP:XAUUSD
EVOLVER -
JOBS    done - | running orb-rr-sweep (ETA 22:30)
HEALTH  gaps 0 | reconnects 0 | errors 0
```

When `NEEDS_ACTION yes`, a `WHY` block follows, with one line per reason and a pointer:

```markdown
NEEDS_ACTION yes
WHY 1 new E-GAP 2h10m, 1 position closed offline → HEALTH.md#gaps
WHY 2 job done orb-rr-sweep → jobs/orb-rr-sweep.md
WHY 3 PROMOTE london_breakout@v3 (P=0.84) → families/london_breakout.md#lineage
```

`NEEDS_ACTION` is computed by the analyzer, never guessed. It is `yes` if any of these happened in the window:

- a new `E-*` or `W-*` flag
- a health gap > 30 min, or errors
- kill-DD above 50% of its limit
- a research job finished
- the evolver created, promoted, retired, dropped or specialized something
- a new `REVIEW.md` item
- R in the window below −10R

## SUMMARY.md (example)

```markdown
# SUMMARY 2026-10-05 W40 | DEMO | eq 101,240 (+1.2% 7d) | open risk 0.6% | up 99.1%
LEGEND N=trades WR=win% E=avg R/trade CI=90% CI of E PF=profit factor DD=max DD in R
       E30=last 30 trades ★=champion ◆=challenger ✕=retired

## LEADERBOARD (live demo, sorted by E, N≥10)
|variant               |st|N  |WR|E    |CI          |PF |DD  |E30  |cost R|
|index_orb@v2          |★ |64 |31|+0.31|+0.05..+0.58|1.6|-6.1|+0.42|0.04|
|london_breakout@v3    |◆ |33 |52|+0.19|-0.07..+0.44|1.4|-4.0|+0.19|0.06|
|rsi2_reversion@v1     |★ |71 |63|-0.09|-0.25..+0.06|0.9|-9.2|-0.21|0.11|
...
(N<10: 6 variants hidden → variants.csv)

## FLAGS
|code    |item                   |detail|
|RETIRE? |rsi2_reversion@v1      |upper CI -0.02 after 41 tr|
|W-SLIP  |XAUUSD                 |slip 0.08R avg (3x base)|
|W-DECAY |ema_pullback@v1        |E30 -0.30 < CI low -0.05|

## EVOLUTION 7d
|when |event   |variant           |change                   |why (finding)|
|10-03|NEW ◆   |london_breakout@v3|rr 2.0→1.5; +adx_min     |F-0412,F-0419|
|10-04|PROMOTE |index_orb@v2      |P(better)=0.86           |            |

## ACCOUNT 7d
trades 212 | E +0.07 | best day +14.2R | worst -9.8R | gaps 3 (total 11h40m) | errors 4 (see HEALTH)
```

## REVIEW.md

Items that need a human only. Each has a recommendation and the one-line reason:

```markdown
|#|family         |item                 |rec  |reason|
|1|london_breakout|cap 10/10 reached    |PRUNE v2,v5,v6|E<0, superseded by v7|
|2|rsi2_reversion |champion bad         |PRUNE family? |all 4 variants E CI<0.05|
```

## HEALTH.md

```markdown
# HEALTH 7d | uptime 99.1% | gaps 3 | reconnects 5 | orders 431 ok / 6 rejected
## GAPS (sleep/offline)
|start UTC       |dur   |positions affected|closed offline|
|10-02 23:10     |7h55m |3                 |1 (OFFLINE_SL)|
## ERRORS (grouped)
|code        |count|first      |last       |example|
|ORD_10016   |4    |10-01 07:00|10-04 07:00|invalid stops XAUUSD (SL<stop level)|
|BROKER_TMO  |2    |10-02 23:10|10-02 23:10|websocket timeout after resume|
```

## Codes

| Code | Meaning |
|---|---|
| `W-SLIP` | Slippage above 2× its 30-day baseline |
| `W-SPREAD` | Spread filter blocking > 30% of triggers |
| `W-LOWN` | Variant active 10+ days with < 10 trades |
| `W-DECAY` | Rolling E30 below the lower end of the all-time CI |
| `W-CAP` | Family at the 10-variant cap |
| `RETIRE?` / `PROMOTE?` | A threshold is near (it happens automatically when met) |
| `E-GAP` | Offline gap; positions may have closed without management |
| `E-RECON` | Broker and journal disagreed and were reconciled |
| `ORD_<code>` | Broker order rejection, grouped by the broker's error code |
| `BROKER_*` | Connection problems with the broker's API (disconnects, auth, token refresh, rate limits) |

## trades.csv columns

`id,variant,sym,side,t_in,t_out,px_in,px_out,sl0,risk,r,mfe_r,mae_r,bars,exit,slip_r,spread_r,hour,wd,vol_reg,trend_reg,ctx`

`ctx` is compact JSON holding the strategy's `learn.context` values and the on/off state of each optional filter.

## Dashboard pages

The pages and the dark visual style (a single soft coral accent) are specified in [FRONTEND.md](FRONTEND.md). The panel reads the same cleaned analyzer tables as these reports, so the charts and `SUMMARY.md` always agree.
