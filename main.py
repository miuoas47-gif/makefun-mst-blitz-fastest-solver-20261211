#!/usr/bin/env python3
"""Minimum spanning tree solver (Kruskal + union-find), tuned for speed.

Reads one undirected weighted graph from /input/<id>.in (or
$MAKEFUN_INPUT_DIR) and writes the MST total weight, or -1 when the
graph is not connected, to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR).

Standard library only. Deterministic: same input, same output, every
run. No network, no randomness, no floating point anywhere (weights go
up to 2**62 - 1 and answers past 2**63, so exact integers throughout).

Speed notes (n <= 50,000, m <= 100,000, wall cap ~1.05-1.28 s per test
including interpreter start):
- Whole-file read + one C-level int parse pass.
- Edges packed into single ints (weight << 32 | u << 16 | v) so the
  sort compares plain ints instead of tuples; packing is built from
  C-level slices zipped together. Loops (u == v) are dropped while
  packing; union-find would skip them anyway.
- Kruskal with an inlined union-find (path halving, union by size),
  stopping as soon as n - 1 edges are taken.
- Fewer than n - 1 edges means disconnected without any sorting.
"""

import os


def solve() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = os.listdir(in_dir)
    names.sort()
    in_name = names[0]
    in_path = os.path.join(in_dir, in_name)
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    out_path = os.path.join(out_dir, stem + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: disconnected.
        ans = -1
    else:
        # Pack each edge as one int: weight in the high bits, then the
        # two endpoints (each < 2**16). Sorting ints orders by weight.
        edges = [
            (w << 32) | (u << 16) | v
            for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])
            if u != v
        ]
        edges.sort()

        parent = list(range(n))
        size = [1] * n

        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            w = e >> 32
            u = (e >> 16) & 65535
            v = e & 65535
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
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    with open(out_path, "wb") as f:
        f.write(str(ans).encode() + b"\n")


if __name__ == "__main__":
    solve()
