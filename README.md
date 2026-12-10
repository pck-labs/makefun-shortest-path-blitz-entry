# makefun-shortest-path-blitz-entry

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/pck-labs/makefun-shortest-path-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/pck-labs/makefun-shortest-path-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast Python 3.13 exact shortest-path solver, for the
[Shortest Path Blitz](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty. It reads a directed weighted graph and its queries from
`/input/<id>.in` and writes the least total weight per query (or -1 if
unreachable) to `/output/<id>.out`.

Queries are grouped by source with duplicates removed; one Dijkstra run per
source, stopping once every target of that source has settled. Exact integer
arithmetic throughout (answers may exceed 2^53); zero-weight edges, self-loops
and parallel edges are handled by plain Dijkstra.
