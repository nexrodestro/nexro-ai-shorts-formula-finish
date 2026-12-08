# Except 3:30 — Repeat Locks, Swap Numbers

Entry for the make.fun competition
[u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
("Best AI Shorts Formula — Lock Hook, Caption & Retention").

`main.py` deterministically writes the formula to `/output/entry.txt`.

## The formula

One locked template, shot the same way every episode; only the numbers swap.

- **Hook lock (0-2s):** 06:00 alarm, blurred money figure, one spoken line —
  "AI farmed testnet overnight—except 3:30." The exception is the open loop;
  the whole short exists to close it.
- **Caption lock:** word-by-word captions, Anton 64 at 68% height,
  white with stroke; money and time in yellow (the stakes), losses in red.
  Same font, size, position, and color rules every episode, so the feed
  recognizes the series before the hook even lands.
- **Retention beats:** a new beat every ~5 seconds — 02:00 claim, the 3:30
  swap (loop-back), 05:00 stake, transaction fail (loop-back), $184 payoff,
  then "2x tomorrow?" cutting straight back to the alarm so the end feeds
  the start.
- **Production lock:** Veo 3.1 at 9:16, ElevenLabs voice at 1.05x, CapCut
  for captions with a cut every 1.5s.

Repeat the locks, swap the numbers: alarm time, claim time, the except
minute, stake, payoff, and tomorrow's multiplier are the only variables.

## Verification

Measured locally by running `python3 main.py <path>` twice and comparing:

- Output text: 279 characters; 280 characters including the trailing newline
  (gate: UTF-8, 1-280 characters at `/output/entry.txt`)
- Output size: 288 bytes (UTF-8; the em dash, loop arrows, and arrow are
  multi-byte)
- Output sha256: `bb0fb9c9f2ce601a256207b0d2b51306d2739a51c793f5831e9096e5ff1b66ce`
- Determinism: two runs compared with `cmp` — byte-identical
