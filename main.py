"""Shortest Path Blitz — fastest solver.

Strategy: one Dijkstra per distinct query source, stopping as soon as that
source's targets are all settled; repeated (s, t) pairs answered once;
distances reused across sources via a generation stamp (no per-source list
allocation); input parsed in one C-level pass (bytes split + map(int)).

Hybrid 0-1 Dijkstra: relaxations along a 0-weight edge go to a FIFO deque
instead of the heap. The deque is popped first: its entries were produced
by already-settled nodes, in non-decreasing settle order, so every deque
entry's distance is <= the heap minimum and the deque stays sorted — the
pop order is exactly Dijkstra order, with the heap's log factor skipped
for 0-weight steps. Stale entries (a node re-reached cheaper) are skipped
by the distance check, on both deque and heap pops.
Reads the single case file from /input, writes answers to /output.
Standard library only; exact Python integers (answers pass 2**53).
"""
import os
from collections import deque
from heapq import heappop, heappush


def main():
    # The harness mounts the case at /input and the answers at /output, and
    # also publishes both paths as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
    # (on the process driver those point at the host directories instead,
    # so reading the variables is what makes local grading work).
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    with open(in_dir + "/" + names[0], "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    ans = [-1] * q

    if m == 0:
        # No edges: only s == t reaches.
        for i in range(q):
            if nums[3 + 2 * i] == nums[3 + 2 * i + 1]:
                ans[i] = 0
    else:
        # ---- adjacency: list of lists of (v, w) ----
        adj = [[] for _ in range(n)]
        for i in range(3, 3 + 3 * m, 3):
            adj[nums[i]].append((nums[i + 1], nums[i + 2]))

        # ---- group queries by source; dedupe (s, t) pairs ----
        by_src = {}
        qb = 3 + 3 * m
        for i in range(q):
            s = nums[qb + 2 * i]
            t = nums[qb + 2 * i + 1]
            if s == t:
                ans[i] = 0
                continue
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [i]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [i]
                else:
                    lst.append(i)

        if by_src:
            dist = [0] * n
            seen = [0] * n
            mark = 0
            push = heappush
            pop = heappop
            for src, tgt in by_src.items():
                if not adj[src]:
                    continue  # every answer from here stays -1
                mark += 1
                dist[src] = 0
                seen[src] = mark
                heap = [(0, src)]
                dq = deque()
                remaining = len(tgt)
                while heap or dq:
                    if dq:
                        du, u = dq.popleft()
                    else:
                        du, u = pop(heap)
                    if du != dist[u]:
                        continue
                    lst = tgt.get(u)
                    if lst is not None:
                        for idx in lst:
                            ans[idx] = du
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = du + w
                        if seen[v] != mark or nd < dist[v]:
                            seen[v] = mark
                            dist[v] = nd
                            if w == 0:
                                dq.append((nd, v))
                            else:
                                push(heap, (nd, v))

    out_id = names[0]
    if out_id.endswith(".in"):
        out_id = out_id[:-3]
    os.makedirs(out_dir, exist_ok=True)
    with open(out_dir + "/" + out_id + ".out", "wb") as f:
        f.write(("\n".join(map(str, ans)) + "\n").encode())


main()
