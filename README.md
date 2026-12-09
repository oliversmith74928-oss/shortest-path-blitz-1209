# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/oliversmith74928-oss/shortest-path-blitz-1209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/oliversmith74928-oss/shortest-path-blitz-1209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Single-source shortest path solver in pure Python 3.13 standard library.

## Approach

- **Grouped Dijkstra**: queries are grouped by source; each distinct source runs
  Dijkstra exactly once and answers all of its queries from that run.
- **Early stop**: a run stops as soon as every target of its source is settled,
  instead of searching the whole graph.
- **Binary heap** (`heapq`) with exact integer distances (no floats), so totals
  past 2^53 stay exact; unreachable targets answer `-1`, `s == t` answers `0`.
- **Flat CSR adjacency** (offset array + parallel target/weight arrays) and a
  timestamped distance array reused across sources, avoiding per-source O(N)
  clears and per-node Python objects on the hot path.
- **Fast I/O**: the whole input is parsed in one pass with `map(int, data.split())`
  and all answers are written in a single `'\n'.join`.

Speed target: far below the 1.65 s cap on the practice test (13,003 nodes,
27,207 edges, 10,000 queries from 3 sources).

## Usage

The program reads `/input/<id>.in` and writes `/output/<id>.out` (with a
stdin/stdout fallback when `/input` holds no file):

```
python3 main.py
```
