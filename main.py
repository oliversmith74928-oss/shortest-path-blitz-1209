import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def main():
    # Locate the single case file in /input; fall back to stdin.
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
        if names:
            in_path = "/input/" + names[0]
            out_path = "/output/" + names[0][:-3] + ".out"
    except OSError:
        in_path = None
    if in_path is None:
        data = sys.stdin.buffer.read()
    else:
        with open(in_path, "rb") as f:
            data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Build CSR adjacency: off[u]..off[u+1] holds u's outgoing edges.
    deg = [0] * n
    idx = 3
    for _ in range(m):
        deg[nums[idx]] += 1
        idx += 3
    off = [0] * (n + 1)
    s = 0
    for i in range(n):
        s += deg[i]
        off[i + 1] = s
    to = [0] * m
    wt = [0] * m
    cur = off[:-1][:]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        p = cur[u]
        to[p] = v
        wt[p] = w
        cur[u] = p + 1
        idx += 3

    # Group query indices by source; within a source, group by target.
    # ans holds the final answer per query index.
    ans = [-1] * q
    by_src = {}
    idx = 3 + 3 * m
    for qi in range(q):
        s_ = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s_ == t:
            ans[qi] = 0
        else:
            d = by_src.get(s_)
            if d is None:
                by_src[s_] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

    dist = [0] * n
    seen = [0] * n
    stamp = 0
    pop = heappop
    push = heappush

    for src, targets in by_src.items():
        stamp += 1
        dist[src] = 0
        seen[src] = stamp
        heap = [(0, src)]
        remaining = len(targets)
        tget = targets.get
        while heap and remaining:
            d, u = pop(heap)
            if seen[u] != stamp or dist[u] != d:
                continue
            lst = tget(u)
            if lst is not None:
                for qi in lst:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            ou = off[u]
            ou1 = off[u + 1]
            for e in range(ou, ou1):
                v = to[e]
                nd = d + wt[e]
                if seen[v] != stamp:
                    seen[v] = stamp
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

    out = "\n".join(map(str, ans))
    if out_path is None:
        sys.stdout.write(out + "\n")
    else:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as f:
            f.write(out + "\n")


if __name__ == "__main__":
    main()
