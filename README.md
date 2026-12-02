# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/FajarRizikAinulyakin/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/FajarRizikAinulyakin/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the make.fun bounty **tiny-checkers-01-run-20261201**: the
strongest checkers engine in 4,096 bytes of Python. `main.py` is the
whole engine — no other file is read at runtime.

## Engine

- 64-bit bitboards (one int per piece kind), alpha-beta + transposition
  table + iterative deepening to a fixed 10,000-node budget per move.
  Captures never consume depth, so the search extends through every
  forced capture; a lone legal move is played at once.
- Move ordering: transposition-table move first, then captures by
  pieces taken, crowning, and piece-square gain.
- Evaluation: material (man 100, king 175) + piece-square terms for
  men (advancement, centre, back-rank guard) and kings
  (centralisation), with a term that makes a material lead count
  more as pieces come off the board.
- Deterministic: fixed node budget, never a clock, no randomness.
  Python 3.13, standard library only. It plays the env at
  `MAKEFUN_ENV_URL` (`/game`, `/move`) until the trial is done.

## Practice results (kit gauntlet, 24 games per trial, 10k nodes/move)

| trial | Elo | W/D/L | clock used |
|---|---|---|---|
| 0 | 1,158 | 7/11/6 | 199 s of 360 s |
| 1 | 1,112 | 3/18/3 | 218 s of 360 s |
| 2 | 1,168 | 10/10/4 | 199 s of 360 s |
| mean | 1,146 | — | — |

House ladder for reference: depth-6 1087, depth-8 1235,
nodes-32k 1285, nodes-125k 1385.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

MIT licensed, see LICENSE.
