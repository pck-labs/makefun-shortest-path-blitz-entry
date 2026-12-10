# Shortest Path Blitz solver.
#
# Reads the single case file in /input/<id>.in and writes one answer per
# query to /output/<id>.out. Exact integer arithmetic throughout (answers
# can pass 2**53), standard library only.
#
# Method: Dijkstra (heapq) once per distinct query source, with queries
# grouped by source and duplicate (s, t) pairs answered together. Each run
# stops as soon as every target asked from that source is settled, so work
# is proportional to the source's reach, not to N * (#sources).
# Zero-weight edges, self-loops and parallel edges are all handled by the
# plain algorithm: a node is settled only when popped with its final
# distance, and s == t answers 0 without ever leaving the source.

import os

INF = 10 ** 18


def main():
    in_dir = "/input"
    out_dir = "/output"

    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    pos = 3
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))

    # Group queries by source, then by target, so duplicate pairs share one
    # answer slot and each source is searched once.
    by_source = {}
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        tgt = by_source.get(s)
        if tgt is None:
            by_source[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q

    from heapq import heappush, heappop

    for s, targets in by_source.items():
        # s == t answers 0 immediately; it needs no search.
        self_q = targets.get(s)
        if self_q is not None:
            for qi in self_q:
                ans[qi] = 0
            if len(targets) == 1:
                continue
        # One dict does both jobs the old set+dict pair did: pop() both tests
        # whether u is still an unsettled target and fetches its query
        # indices, so each heap pop costs one hash lookup instead of two,
        # and no per-source set is allocated.
        pending = dict(targets)
        if s in pending:
            del pending[s]
        remaining = len(pending)

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        adj_local = adj
        dist_local = dist
        while heap:
            d, u = heappop(heap)
            if d != dist_local[u]:
                continue
            lst = pending.pop(u, None)
            if lst is not None:
                for qi in lst:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            du = d
            for v, w in adj_local[u]:
                nd = du + w
                if nd < dist_local[v]:
                    dist_local[v] = nd
                    heappush(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "wb") as f:
        f.write("\n".join(map(str, ans)).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
