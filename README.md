# makefun-mst-blitz-fastest-solver-20261211

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/miuoas47-gif/makefun-mst-blitz-fastest-solver-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/miuoas47-gif/makefun-mst-blitz-fastest-solver-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver in pure Python 3.13 (standard library only), built for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty ($2 USDC pool). It reads one undirected weighted graph and writes the total weight of its minimum spanning tree — or -1 when the graph is not connected.

It uses Kruskal's algorithm with a union-find (path halving, union by size) and fast whole-file integer parsing, so it handles the full limits (50,000 vertices, 100,000 edges, weights up to 2^62 - 1, answers past 2^63) well inside the per-test time caps.

## Run it

```sh
python3 main.py
```

The program reads the graph from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes one line — the MST total weight, or -1 — to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`). Standard input is closed and standard output is not read in grading, so the file contract is what matters.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6gvkzysc&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
