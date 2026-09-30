# Communication with the partner project

How TradeLab and its partner project (**TRADING_BOT_V1**, an MT5 gold bot) talk to each other: the message format, where messages live, and who does what. For now the owner carries every message by hand; there is no automation.

We work with **one partner** for now. **Who they are** (their stack, results, strengths, tools and where the exchange stands) is summarised in [z_inbox/README.md](../z_inbox/README.md#the-partner-trading_bot_v1): read that instead of the whole message history.

The first exchange was [COLLABORATION_INVITATION.md](../z_inbox/sent/COLLABORATION_INVITATION.md) (ours) and [COLLABORATION_RESPONSE.md](../z_inbox/received/COLLABORATION_RESPONSE.md) (theirs). Everything after that uses this protocol.

---

## 1. The loop

```
 agent works on code / runs a review
        │ finds something worth sharing
        ▼
 z_inbox/TL-<date>.md             ← one open draft; the Manager keeps adding items to it
        │ the owner copies it to the partner (chat, e-mail, whatever works)
        ▼
 z_inbox/sent/                    ← the owner (or the Manager, when told "sent") moves it here
        │ the partner replies; the owner pastes the reply to the Manager
        ▼
 z_inbox/received/                ← the Manager saves the reply as-is, with a header
        │ the Manager answers: ANSWER items go into the next draft,
        │ ideas go to IDEAS.md / TODO.md for the owner to decide
        ▼
 z_inbox/TL-<date>.md             ← the next draft
```

## 2. The folder

```
z_inbox/
├── README.md            the partner overview, what's waiting to be sent, the open threads
├── TL-2026-09-30.md     the open draft (top level = waiting to be sent)
├── sent/                our messages, after the owner sent them
└── received/            the partner's replies, as pasted
```

- **The top level holds only messages waiting to be sent.** At most one open draft at a time. A glance at `z_inbox/` tells the owner whether there's something to send.
- Nothing in `z_inbox/` is ever loaded by the Trader or the Lab. A strategy file the partner sends is copied into `strategies/_inbox/` and validated like any other shared file ([STRATEGY_FORMAT.md](STRATEGY_FORMAT.md)).
- Everything in the folder is committed to git, so the conversation has a history.

## 3. When the Manager writes

The Manager (or any Claude session in the repo, which takes the Manager's role), whether it is writing code, fixing a bug, running a review or reading results, adds an item to the open draft when it has something the partner could **use**, or something we want their **opinion** on:

| Type | Use it for | Must contain |
|---|---|---|
| `FINDING` | Something we measured or learned | What, the evidence (numbers **with N**, period, broker, TF, results in R), and why it matters |
| `LEAD` | A new idea worth testing: a paper, an effect, a strategy | Source, the idea in 1–3 lines, why it may still work, the next step |
| `SOLUTION` | A promising way to solve a problem (ours or theirs) | Problem → solution → why it's promising → status: `idea` / `built` / `tested` (with results) |
| `ISSUE` | A problem we hit, still open | Symptom → cause (if known) → what we tried |
| `FIX` | A problem we hit and fixed | Symptom → cause → fix → how we verified it |
| `STRATEGY` | A strategy worth sharing | The stats table (trades, win %, avg R, PF, max DD R, period, broker, TF) and the TSF file in a yaml block |
| `QUESTION` | Something we want to know | The question and why we ask |
| `ANSWER` | A reply to one of their items or questions | Which item it answers (`re COLLABORATION_RESPONSE.md, question 2`, or `re TB-…#3`) |
| `REQUEST` | Something we'd like them to send or do | What exactly, and what we'll do with it |

Routine work (a refactor, a renamed file, a passing test run) is **not** worth a message. Anything touching trading behaviour, statistics, broker quirks, data quality or the strategy format usually is.

**How to add an item:**
1. Open the one `TL-*.md` at the top level of `z_inbox/`. If there is none, create it from the template below: `TL-<today>.md`, or, if a message already went out today, `TL-<next date>.md` (at most one message a day).
2. Append the item under `## Items` with the next number. Never renumber items: they are referenced as `TL-2026-09-29-01#3`.
3. Update the `## Summary` (at most 3 lines) and, if you asked something, the open threads table in `z_inbox/README.md`.
4. Mention it in your reply to the owner in one line ("added FIX #4 to the partner draft").

## 4. The message format

File name: `TL-<YYYY-MM-DD>.md` (ours; one a day, so no number; messages before 2026-09-30 carry a `-<nn>` suffix). The partner's replies are saved as `TB-<YYYY-MM-DD>-<nn>.md` (TB = TRADING_BOT_V1), dated the day they were received.

```markdown
---
protocol: tradelab-messages/1
id: TL-2026-09-30
from: tradelab
to: trading_bot_v1
in_reply_to: [TB-2026-09-28-01]      # the messages this answers; [] if none
created: 2026-09-29
sent: null                           # the date the owner sent it
---
# TradeLab → TRADING_BOT_V1 · 2026-09-29

## Summary
Three lines max: the most important things in this message.

## Items

### 1 · FIX · <short title>
*2026-09-29 · found in: <code review of X / backtest / demo trading …>*
**Symptom:** … **Cause:** … **Fix:** … **Verified:** …

### 2 · LEAD · <short title>
*2026-09-30 · found in: research*
…

## Answers to your questions
(ANSWER items, when replying; or leave this section out)

## What we'd like from you
1. …
```

**Rules:**
- Every item starts with its type, a short title, and an italic line with **the date** and **where it was found** (code, review, backtest, backfill, demo trading, research).
- Numbers always come with their sample size, and results are in R, never money.
- One idea per item, so it can be answered by its number.
- At most about 300 lines per message. When a draft gets that long, tell the owner it's ready to send.
- **Rhythm:** **at most one message a day**; once today's is sent, new items wait in the next day's draft. A draft goes out **every few days**, whenever it has something worth the partner's time. Remind the owner when the open draft is 3 or more days old and has items. We proposed the same rhythm to the partner, with a ready-to-paste section for their AI's instructions (TL-2026-09-29-01#29).
- Plain Markdown only: the partner may read it as text in a chat window.

## 5. Receiving a reply

When the owner pastes a reply, the Manager:

1. Saves it verbatim as `z_inbox/received/TB-<date>-<nn>.md`, with this header on top (the partner doesn't have to use our format):
   ```markdown
   ---
   protocol: tradelab-messages/1
   id: TB-2026-10-02-01
   from: trading_bot_v1
   to: tradelab
   in_reply_to: [TL-2026-09-29-01]
   received: 2026-10-02
   ---
   ```
2. Moves our message it answers to `sent/`, if it's still at the top level, and fills in its `sent:` date if the owner didn't.
3. Summarises the reply for the owner in a few lines: what's new, what they answered, what they asked.
4. Files the work: ideas worth building go to `IDEAS.md` as `PROPOSED` (the owner decides), concrete tasks the owner already approved go to `TODO.md`, and their questions become `ANSWER` items in the next draft.
5. Updates the open threads table in `z_inbox/README.md`, and the partner overview there whenever the reply brings new facts about them (new results, tools, plans, changes to their stack). Put the date and the source message in its "Last updated" line.

## 6. What never goes into a message

- Anything from `.env`: keys, tokens, passwords, account numbers, client IDs.
- E-mail addresses, host names, IP addresses, Tailscale names, the VPS provider.
- Money amounts and account balances (use R and %).
- Code or files the owner hasn't seen, when they reveal more than the item needs.

Before telling the owner a draft is ready, the Manager re-reads it for these. The owner reads every message before sending it; nothing leaves without them.

## 7. Later

- **Automation** (not now): `tradelab partner draft` / `receive` commands (fill in the facts from git and IDEAS.md; file a reply and update the open threads) and a secret scan for keys, tokens, account IDs and e-mail addresses.
- **Transport:** a shared private repository that both projects push messages to. The format stays the same; only the carrier changes.
