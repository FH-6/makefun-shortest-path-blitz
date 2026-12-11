# Shortest Path Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/FH-6/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/FH-6/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on [make.fun](https://make.fun).

`main.py` (Python 3.13, standard library only) answers single-source shortest-path queries on large sparse directed graphs with non-negative integer edge weights.

## How it works

- **File I/O, not stdio.** Reads the case from `/input/<id>.in`, writes answers to `/output/<id>.out`.
- **Input:** first line `N M Q`, then `M` lines `u v w` (directed edge), then `Q` lines `s t` (one query each).
- **Output:** `Q` lines, one per query in input order — the shortest distance `s → t`, `-1` if unreachable, `0` if `s == t`. Exact big integers (never floats), so answers past 2^53 stay exact.
- **One Dijkstra per distinct source.** Queries are grouped by source and duplicate `(s, t)` pairs are answered once. Each run stops early as soon as every target asked from that source is settled.
- **Speed:** fast bulk parsing (`map(int, data.split())`), adjacency lists, `heapq` with bound locals, a single pair of distance/seen arrays reused across sources via an epoch stamp (no per-source allocation), `gc` disabled, and a fast path for `M == 0`.

## Verification

All 4 public examples from the bounty kit pass exactly, including the practice test (`p1-practice`, 13,003 nodes / 27,207 edges / 10,000 queries from 3 sources) in ~0.05 s on the build machine. Synthetic maximum-size tests (N=25,000, M=60,000, Q=50,000) run in ~0.10–0.19 s. Also checked against an independent Floyd–Warshall oracle on 30 small random graphs (self-loops, parallel edges, zero weights, weights up to 10^12) and on a chain whose answers exceed 2^53.

## License

MIT — see [LICENSE](LICENSE).
