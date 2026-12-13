# MST Blitz Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/saranasoft/mst-blitz-solver/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/saranasoft/mst-blitz-solver/reward.svg)

Fastest-solver entry for the make.fun **Minimum Spanning Tree Blitz**
bounty: read one undirected weighted graph from `/input/<id>.in`
(n ≤ 50,000, m ≤ 100,000, 0 ≤ w < 2⁶²) and write the total weight of a
minimum spanning tree — or `-1` if disconnected — to `/output/<id>.out`.
Python 3.13, standard library only. The answer can exceed 2⁶³, so it is
computed with exact Python ints end to end.

## Approach

Kruskal, tuned by benchmarking variants on synthetic 50k-vertex /
100k-edge graphs:

- **Header early exits**: `n == 1` → `0`, `m < n - 1` → `-1`, decided
  from the first line without parsing any edge.
- **C-speed parsing**: `map(int, data.split())`, walked in triples via
  `zip(it, it, it)`.
- **Packed edges**: each edge is one int, `(w << 32) | (u << 16) | v`
  (u, v < 2¹⁶). Sorting packed ints beat sorting `(w, u, v)` tuples,
  key-sorts, and index sorts; `w = e >> 32` is decoded only for edges
  actually taken.
- **Union-find**: iterative find with path halving, union by size,
  early exit once n − 1 edges are taken. Loops and parallel edges need
  no special casing.

Rejected after benchmarking: Prim + `heapq` (~2.4× slower), tuple/key/
index sorts, rank-bytearray union, skipping loops while packing, and a
`heapq.nsmallest` pre-filter for dense graphs (fewer than ~4n cheapest
edges usually don't span, so the fallback sort ate the gain).

## Timing (local, Python 3.12, min of 9)

| case | time |
| --- | --- |
| 50k vertices / 100k edges, w < 2⁶² | ~170 ms |
| 50k / 100k, small weights | ~153 ms |
| 50k / 100k, disconnected | ~169 ms |
| 1k / 100k dense | ~115 ms |
| practice example (17.6k / 50.6k) | ~74 ms |

Well inside the 1.05–1.28 s per-test caps.

## License

MIT — see [LICENSE](LICENSE).
