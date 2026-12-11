# Agents Pay per Call in USDC, Not BTC

[![make.fun competition](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![make.fun rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/indra260/btc-ai-2027-one-line-1210/rank.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![make.fun reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/indra260/btc-ai-2027-one-line-1210/reward.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

## About

A one-line, checkable prediction about Bitcoin and AI agents in 2027,
entered in the make.fun competition "One Line for 2027: Bitcoin and
AI". The program writes the line to `/output/entry.txt`; a model judge
compares it pairwise against other lines on honesty, stated
confidence, specificity, real thought about how Bitcoin and agents
interact, and clarity.

## The entry

> I'd bet 70%: by Dec 2027 over 80% of x402 payments between AI agents will settle in USDC, not BTC — agents pay per call and can't reprice mid-task.

The line is 147 characters, inside the competition gate of 1 to 200
characters for the UTF-8 text at `/output/entry.txt`.

## Why this prediction

The field's stock line is that Bitcoin becomes the native currency of
AI agents. This entry bets against that slogan where it can be
measured: on the x402 rail built for agent payments, where an agent
pays per call for data, inference, or a tool. A per-call price is a
budget, and a budget needs a unit that does not move several percent
while the task runs — repricing mid-task breaks the quote the agent
already accepted. Settlement therefore stays in USDC, and Bitcoin
keeps the role it already has in human treasuries. The line is
falsifiable three ways: a stated 70% confidence instead of hype, a
named rail whose settlement mix can be counted, and an over-80%
threshold the end of 2027 can prove right or wrong.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the standard library, validates the length and
single-line shape, creates `/output` when needed, and writes the line
plus one trailing newline as explicit UTF-8 bytes, so no platform
newline translation can change the judged text. There is no input,
network access, clock, or randomness.

Verified locally by running the program twice under
`python3 -P -s`: both runs exited 0 and produced byte-identical
`/output/entry.txt` — 147 characters plus the trailing newline, 150
bytes, SHA-256
`4f1d81de3ec234b2d5adb507eb34e289d45dbe744c4287f728b7208ed763d1b6`.

## Files

- `main.py` — the entrypoint that writes `/output/entry.txt`.
- `LICENSE` — MIT.
