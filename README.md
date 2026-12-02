# checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/haochenzhang218-ship-it/checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/haochenzhang218-ship-it/checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in 4,064 bytes of Python — a [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty entry.

`main.py` is the whole engine: 4,064 bytes as committed, Python 3.13, standard
library only. It plays the house gauntlet through the env over HTTP and
searches to a fixed node budget, never a clock, so every trial replays the
same moves.

## How it plays

- 32-square array board, negamax alpha-beta with a transposition table and
  killer-move ordering.
- Quiescence search over forced captures only; crowning ends the move,
  captures are compulsory, multi-jumps continue with the same piece.
- Material (man 100, king 175) plus piece-square tables: men advance toward
  crowning with a centre bonus and a back-rank guard bonus, kings centralise.
  The 40-ply no-capture rule and the 400-ply cap score 0 inside the search.
- Fixed budget of 24,000–28,000 nodes per move (about 0.2 s, inside the
  10 s move limit and the 360 s trial clock). Deterministic: no clock, no
  unseeded randomness, no model calls.

## Practice trials

Local practice trials against the house ladder (24 games each, adaptive
level, house evaluation jittered per game):

- **trial-0: 6 wins, 10 draws, 8 losses — Elo 1225**
- **trial-1: 4 wins, 15 draws, 5 losses — Elo 1196**

Mean **~1210**, around the house depth-8 level (1235) and above the
checkers-lite baseline the bounty requires beating. Move generation was
fuzz-checked against the kit env's own legal-move lists (157 positions,
exact match).

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
