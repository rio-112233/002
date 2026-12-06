# 002

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rio-112233/002/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rio-112233/002/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine (8x8 English draughts) in under 4 KB of Python.
Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB
of Python, 1 December 2026" bounty, $250 in USDC.

## Run it

```sh
python3 main.py   # plays a game vs the env at $MAKEFUN_ENV_URL
```

With no env set, it reads a board on stdin (32 chars, `wWbB.`), prints its
best move (e.g. `c3d4`, multi-jumps as `a3c5e7`), or the best move from the
start position when stdin is empty.

## Engine

- 32-square board, forced captures, multi-jumps, kinging ends the move
- Negamax alpha-beta with transposition table, move ordering (captures
  first), capture-only quiescence, iterative deepening to depth 10
- Fixed node budget (12,000 nodes) per move: deterministic, no clock,
  no randomness, no model calls, stdlib only
- Evaluation: material (man 100, king 300), advancement, centre,
  back-rank guard

## Licence

MIT — see `LICENSE`.
