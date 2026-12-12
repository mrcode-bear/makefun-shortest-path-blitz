import heapq
import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as fh:
    data = list(map(int, fh.read().split()))

n, m, q = data[0], data[1], data[2]
adj = [[] for _ in range(n)]
pos = 3
for _ in range(m):
    u, v, w = data[pos], data[pos + 1], data[pos + 2]
    adj[u].append((v, w))
    pos += 3

by_source = {}
for idx in range(q):
    s, t = data[pos], data[pos + 1]
    pos += 2
    by_source.setdefault(s, []).append((t, idx))

answers = [-1] * q
push, pop = heapq.heappush, heapq.heappop
for source, targets in by_source.items():
    wanted = {}
    for t, idx in targets:
        wanted.setdefault(t, []).append(idx)
    dist = {source: 0}
    heap = [(0, source)]
    remaining = len(wanted)
    while heap and remaining:
        d, u = pop(heap)
        if d != dist.get(u):
            continue
        if u in wanted:
            for idx in wanted.pop(u):
                answers[idx] = d
            remaining -= 1
            if not remaining:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist.get(v, 1 << 62):
                dist[v] = nd
                push(heap, (nd, v))

with open("/output/" + name[:-2] + "out", "w") as fh:
    fh.write("\n".join(map(str, answers)) + "\n")
