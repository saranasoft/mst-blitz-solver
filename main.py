"""Minimum Spanning Tree Blitz solver: Kruskal, fastest stdlib Python.

Entry for the make.fun MST Blitz bounty (fastest solver wins).
Reads the only file /input/<id>.in, writes /output/<id>.out:
the total weight of a minimum spanning tree, or -1 if disconnected.

Bounds: n <= 50,000, m <= 100,000, 0 <= w < 2**62 (answer may exceed
2**63, so plain Python ints throughout -- no float, no fixed width).

Approach (chosen by benchmarking variants on synthetic 50k/100k graphs):
- Header first: n == 1 -> 0 and m < n - 1 -> -1 without parsing edges.
- Parse with map(int, data.split()) -- tokenising and int conversion
  both run in C; zip(it, it, it) walks the token stream in triples.
- Each edge packed into one int, (w << 32) | (u << 16) | v (u, v <
  2**16 since n <= 50,000): sorting a list of ints beats sorting
  (w, u, v) tuples, and w = e >> 32 is only decoded for taken edges.
- Kruskal with union-find: iterative find with path halving, union by
  size, early exit once n - 1 edges are taken. Loops (u == v) and
  parallel edges need no special casing: a loop's endpoints share a
  root, and sorting keeps the cheapest parallel edge first.

Benchmarked and rejected: tuple edges via strided-slice zip, sort with
key=itemgetter(2), sort indices by key=ws.__getitem__, Prim + heapq,
rank-bytearray / no-size union, skipping loops while packing, and a
heapq.nsmallest pre-filter for dense graphs (k < 4n smallest edges
usually do not span, so the fallback sort ate the gain).
"""

import os


def solve(data):
    # Header: "n m\n" -- parse just it for the two instant answers.
    sp = data.find(b" ")
    nl = data.find(b"\n", sp)
    n = int(data[:sp])
    if n == 1:
        return 0
    m = int(data[sp + 1:nl])
    if m < n - 1:
        return -1

    it = map(int, data.split())
    next(it)
    next(it)
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        # find(u) / find(v) with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    names = os.listdir("/input")
    name = names[0]
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    ans = solve(data)
    out = "/output/" + name[:-3] + ".out" if name.endswith(".in") \
        else "/output/" + name + ".out"
    try:
        with open(out, "w") as fh:
            fh.write(str(ans))
            fh.write("\n")
    except FileNotFoundError:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w") as fh:
            fh.write(str(ans))
            fh.write("\n")


if __name__ == "__main__":
    main()
