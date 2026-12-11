# Agents Budget in Stablecoins, Humans Hoard the Bitcoin

[![make.fun competition](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![make.fun rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/indra260/btc-ai-2027-one-line-1210/rank.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![make.fun reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/indra260/btc-ai-2027-one-line-1210/reward.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

## The entry

> I'd bet 65%: by end-2027 fewer than 1 in 5 payments between AI agents will settle in Bitcoin — agents will budget in stablecoins and leave BTC to human treasuries.

The line is 163 characters, inside the competition gate of 1 to 200
characters for the UTF-8 text at `/output/entry.txt`.

## Why this prediction

The field's stock line is that Bitcoin becomes the native currency of
AI agents. This entry bets against that slogan on a practical point:
an agent pricing a task needs a unit of account that does not move
several percent while the work is running. Budgeting therefore points
to stablecoins, while Bitcoin stays where it already sits, in human
and corporate treasuries. That division of labour is the actual
meeting point between agents and Bitcoin, and the line makes it
falsifiable two ways — a stated 65% confidence instead of hype or a
guarantee, and a fewer-than-1-in-5 settlement threshold that the end
of 2027 can prove right or wrong.

`DUEL.md` records the internal duel behind the choice: fourteen
candidates from different mechanisms, the reasons the vague and
hyped ones lose under the published judge brief, and the head-to-head
among the top three. It documents the decision; only the line above
is judged.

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
`python3 -P -s`: both runs exited 0 with no stdout or stderr and
produced byte-identical `/output/entry.txt` — 163 characters plus the
trailing newline, 166 bytes, SHA-256
`88b67e73a63861096aa2a04a82a487fb9c86e0f165f5df5e32136cc63367f05d`.

## Files

- `main.py` — the entrypoint that writes `/output/entry.txt`.
- `DUEL.md` — the candidate duel behind the chosen line.
- `LICENSE` — MIT.
