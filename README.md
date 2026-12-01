# Tiny Checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sastra-wev/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sastra-wev/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A complete 8x8 English draughts engine in a single ~4 KB Python file: bitboards on the 32 dark squares, negamax alpha-beta with iterative deepening to a fixed node budget (never a clock, fully deterministic), a bounded transposition table, and capture extensions so no leaf is evaluated mid-jump. Evaluation values kings at 300 against 100 for a man, adds formula piece-square terms (advancement, centre, back-rank guard, king centralisation) and a trade term that presses a material lead as pieces come off.
