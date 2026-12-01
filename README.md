# Tiny checkers engine: 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kiroroai/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kiroroai/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single `main.py` of at most
4,096 bytes, standard-library Python only. It plays the house ladder
through the env at `MAKEFUN_ENV_URL`: `POST /game` serves the game in
play, `POST /move` plays a move, and the trial ends when `/game` answers
`{"status": "done"}`.

## How it plays

Bitboard move generation (compulsory captures, multi-jumps, crowning ends
the move), negamax alpha-beta with a transposition table, capture
quiescence, move ordering by table move, captures, crowning and a history
table, and iterative deepening under a fixed node budget per move. The
evaluation is material (man 100, king 280) plus piece-square terms for
advancement, centre and back-rank guard, and a trade term that grows as
pieces come off. No model calls, no wall clock in the search, no unseeded
randomness: every move follows from the position alone, so a replay plays
the same moves.
