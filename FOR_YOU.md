# FOR_YOU.md: notes for the owner from cloud sessions

## Session reviews

- 2026-11-02 · Inventor (Opus 5.5): +0 (9 of 10). Slowed by: the same as 10-31: a planned job (eu_close on GER40) had
  already been tried on 10-25, found only in a PLAN.md Inventions line, not in failed.md; and golden_master v10's official
  auto-placebo still showed a pre-fix p (0.001 vs the fixed 0.085), so the proven check needs two files. Improvement: when
  the placebo code changes, the Lab should re-run the auto-placebo of every candidate it affects (a version hash of
  the job code in the job's state), so the file of record is never stale.
- 2026-10-31 · Inventor (Opus 5.5): +1 (gold_friday v3, 8 of 10). Slowed by: backtests.csv has rows whose `score` field
  holds a stray data-warning text (keltner_d1_trend ALL rows: `2018-10)"`), so a plain CSV read breaks; and my first idea
  (keltner_d1 on new markets) had already run on 10-15, found only by grepping control/jobs. Improvement: a
  `tradelab jobs find <family>` listing every job already run on a family, read before planning one.
- 2026-11-01 Executor (Sonnet 5.5): the day plan's two builds were quick; the time went on a 15-file inbox of idle reports whose drafts the Lab had already archived, and on finding bet 2's scores (backtests.csv lags BACKFILL.md by a run). Improvement: `tradelab plan status` could print each bet's v2 vs v1 scores from BACKFILL.md so the decision rule is one look; and the inbox review could be done by the Lab for imported-then-archived drafts.
