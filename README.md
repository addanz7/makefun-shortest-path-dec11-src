# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/addanz7/makefun-shortest-path-dec11-src/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/addanz7/makefun-shortest-path-dec11-src/reward.svg)

Exact shortest-path solver for large sparse directed graphs with
non-negative integer edge weights, in pure Python 3.13 (standard
library only, no network).

## Protocol

`main.py` reads every `/input/<id>.in` and writes `/output/<id>.out`
(`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override the directories;
piped stdin is a fallback). Each input holds `N M Q`, then `M` directed
edges `u v w`, then `Q` queries `s t`; the output is the minimum total
weight from `s` to `t` per query, or `-1` if unreachable. Node ids may
be 0-based or 1-based — both are detected and handled.

## Algorithm

Queries are grouped by source, so each distinct source runs Dijkstra
(binary heap) only once, stopping as soon as every target of that
group has been settled. The distance array is timestamped and reused
across sources, avoiding O(N) resets when there are many sources.
Zero-weight edges are handled naturally by Dijkstra.

## Run

```sh
python3 main.py            # /input/*.in -> /output/*.out
echo "4 4 2
0 1 5
1 2 3
0 2 20
2 3 7
0 3
3 0" | python3 main.py     # stdin fallback, prints 15 and -1
```
