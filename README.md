# Tiny Checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sastra-wev/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sastra-wev/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in a single `main.py` of at most 4,096 bytes, Python 3.13 standard library only.

Bitboard board on the 32 dark squares; negamax alpha-beta with iterative deepening to a fixed node budget (never a clock), a transposition table, history ordering, and capture extensions at the leaves — captures are forced, so a leaf is never left mid-exchange. Evaluation: material (king 300), piece-square tables for advancing men and centralised kings, back-rank guard, and a trade term that amplifies a material lead as pieces come off so won endgames convert before the 40-ply no-capture draw.
