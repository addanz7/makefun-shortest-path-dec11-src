#!/usr/bin/env python3
"""Shortest Path Blitz solver.

Scoring protocol: reads every /input/<id>.in and writes /output/<id>.out
(MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override; stdin is a fallback).
Each input holds "N M Q", then M directed edges "u v w" (non-negative
integer weights), then Q queries "s t"; output is the minimum total
weight from s to t per query, or -1 if unreachable.

Node ids may be 0-based or 1-based; both are handled. Queries are
grouped by source so each distinct source runs Dijkstra (binary heap)
only once, stopping as soon as every target of that group is settled.
Standard library only, no network.
"""
import heapq
import os
import sys


def solve_data(data):
    if len(data) < 3:
        return ""
    n, m, q = data[0], data[1], data[2]
    idx = 3
    edges = []
    min_id = None
    max_id = -1
    for _ in range(m):
        if idx + 2 >= len(data):
            break
        u, v, w = data[idx], data[idx + 1], data[idx + 2]
        idx += 3
        edges.append((u, v, w))
        lo = u if u < v else v
        hi = v if u < v else u
        if min_id is None or lo < min_id:
            min_id = lo
        if hi > max_id:
            max_id = hi
    queries = []
    for _ in range(q):
        if idx + 1 >= len(data):
            break
        s, t = data[idx], data[idx + 1]
        idx += 2
        queries.append((s, t))
        lo = s if s < t else t
        hi = t if s < t else s
        if min_id is None or lo < min_id:
            min_id = lo
        if hi > max_id:
            max_id = hi

    # 1-based detection: an id equal to N can only be 1-based; a minimum
    # id of 1 with no 0 is treated as 1-based too (shifting every id by
    # one is a graph isomorphism, so distances are unchanged either way).
    offset = 0
    if min_id is not None and min_id != 0 and (max_id == n or min_id == 1):
        offset = 1

    size = max(n, max_id - offset + 1)
    adj = [[] for _ in range(size)]
    for u, v, w in edges:
        adj[u - offset].append((v - offset, w))

    answers = [-1] * len(queries)
    by_source = {}
    for i, (s, t) in enumerate(queries):
        by_source.setdefault(s - offset, []).append((t - offset, i))

    # Timestamped dist array: reused across sources without O(N) resets.
    dist = [0] * size
    seen = [0] * size
    mark = 0
    heappop = heapq.heappop
    heappush = heapq.heappush
    for s, targets in by_source.items():
        mark += 1
        remaining = {t for t, _ in targets}
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        settled = {}
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in remaining:
                settled[u] = d
                remaining.discard(u)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t, i in targets:
            if t in settled:
                answers[i] = settled[t]

    return "\n".join(map(str, answers))


def main():
    # Scoring protocol: read every /input/<id>.in, write /output/<id>.out.
    # MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the directories.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    except OSError:
        names = []
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as f:
                data = list(map(int, f.read().split()))
            text = solve_data(data)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
                f.write(text + ("\n" if text else ""))
        return
    # Fallback: data piped on stdin (never blocks waiting for a terminal).
    try:
        if sys.stdin.isatty():
            return
        import select

        if not select.select([sys.stdin.buffer], [], [], 0)[0]:
            return
        raw = sys.stdin.buffer.read()
    except Exception:
        return
    if raw.strip():
        text = solve_data(list(map(int, raw.split())))
        if text:
            sys.stdout.write(text + "\n")


if __name__ == "__main__":
    main()
