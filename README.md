# tiny-checkers-bitboard

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/aiyourmom/tiny-checkers-bitboard/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/aiyourmom/tiny-checkers-bitboard/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4,095-byte checkers engine in pure Python 3.13 stdlib: 64-bit bitboards with bulk-shift move generation, negamax alpha-beta with late-move reductions, a transposition table and killer moves, searched under a fixed node budget that is a deterministic function of the opponent's rating — never a clock, no model calls. It plays 8x8 English draughts (OpenSpiel dialect: compulsory capture, multi-jumps, crowning ends the move) against the house ladder through the make.fun env, one trial of up to 24 games.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
