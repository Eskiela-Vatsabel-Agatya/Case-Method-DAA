"""
Nama: Eskiela Vatsabel Agatya
NIM: L0125010
Kelas: Informatika B
"""
import heapq
import itertools
import random
import signal

NIM_LAST_TWO = 10
D1, D2 = NIM_LAST_TWO % 10, NIM_LAST_TWO // 10   # d1 = Y = 0, d2 = X = 1
D3 = (D1 + D2) % 10                              # d3 = 1
INF = 10 ** 9


# Soal 1
P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
KP, KQ = 19, 11


def binary_trace(A, K):
    i, j, step, rows = 1, len(A), 0, []
    while True:
        if i > j:
            rows.append(("-", i, j, "-", "-", "i > j, idx = -1"))
            return rows, -1, step
        mid = (i + j) // 2
        step += 1
        a = A[mid - 1]
        if a == K:
            rows.append((step, i, j, mid, a, f"A(mid) = K, idx = {mid}"))
            return rows, mid, step
        if a < K:
            rows.append((step, i, j, mid, a, f"A(mid) < K, i = {mid + 1}"))
            i = mid + 1
        else:
            rows.append((step, i, j, mid, a, f"A(mid) > K, j = {mid - 1}"))
            j = mid - 1


def interp_trace(A, K):
    i, j, step, rows = 1, len(A), 0, []
    while True:
        if i > j:
            rows.append(("-", i, j, "-", "-", "i > j, idx = -1"))
            return rows, -1, step
        if K < A[i - 1] or K > A[j - 1]:
            rows.append(("-", i, j, "-", "-", f"K outside [A({i}), A({j})], idx = -1"))
            return rows, -1, step
        if A[j - 1] == A[i - 1]:
            mid, note = i, " (divisor 0, compare directly)"
        else:
            mid = i + ((j - i) * (K - A[i - 1])) // (A[j - 1] - A[i - 1])
            note = ""
        step += 1
        a = A[mid - 1]
        if a == K:
            rows.append((step, i, j, mid, a, f"A(mid) = K, idx = {mid}{note}"))
            return rows, mid, step
        if a < K:
            rows.append((step, i, j, mid, a, f"A(mid) < K, i = {mid + 1}{note}"))
            i = mid + 1
        else:
            rows.append((step, i, j, mid, a, f"A(mid) > K, j = {mid - 1}{note}"))
            j = mid - 1


def show(title, rows, idx, probes):
    print(title)
    print(f"{'step':>5} {'i':>4} {'j':>4} {'mid':>5} {'A(mid)':>7}  decision")
    for r in rows:
        print(f"{str(r[0]):>5} {str(r[1]):>4} {str(r[2]):>4} {str(r[3]):>5} {str(r[4]):>7}  {r[5]}")
    print(f"idx = {idx}, probes = {probes}\n")


print(f"d1={D1}, d2={D2}, d3={D3}\n")
for name, A, K in [("P", P, KP), ("Q", Q, KQ)]:
    r, idx, pr = binary_trace(A, K)
    show(f"Binary search, K={K} in {name}", r, idx, pr)
    r, idx, pr = interp_trace(A, K)
    show(f"Interpolation search, K={K} in {name}", r, idx, pr)


def interpolation_search_original(A, K):
    i, j = 0, len(A) - 1
    while i <= j:
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid
        else:
            j = mid - 1
    return -1


def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[j] == A[i]:
            return i if A[i] == K else -1
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


HAS_ALARM = hasattr(signal, "SIGALRM")   # not available on Windows
if HAS_ALARM:
    signal.signal(signal.SIGALRM, _on_alarm)


def run_limited(fn, A, K, seconds=2):
    if HAS_ALARM:
        signal.alarm(seconds)
    try:
        return fn(A, K)
    except _Timeout:
        return "does not stop (2 s)"
    except Exception as exc:
        return f"{type(exc).__name__}"
    finally:
        if HAS_ALARM:
            signal.alarm(0)


print("Testing the original and corrected code (0-based indices)")
for label, A, K in [("KP=19 in P", P, 19), ("KQ=11 in Q", Q, 11), ("K=50 in P", P, 50),
                    ("K=100 in P", P, 100), ("K=1000000 in P", P, 1000000)]:
    loops_forever = label in ("KP=19 in P", "KQ=11 in Q", "K=50 in P")
    if loops_forever and not HAS_ALARM:
        original = "skipped (no timeout here, would loop forever)"
    else:
        original = run_limited(interpolation_search_original, A, K)
    print(f"{label:16s} original: {original!s:28s} corrected: {run_limited(interpolation_search, A, K)}")

rng = random.Random(1)
wrong = 0
for _ in range(20000):
    A = sorted(rng.sample(range(0, 200), rng.randint(1, 15)))
    K = rng.randint(-5, 205)
    expected = A.index(K) if K in A else -1
    if interpolation_search(A, K) != expected:
        wrong += 1
print(f"Random check, wrong answers out of 20000: {wrong}\n")


# Soal 2
ASSISTANTS = ["a", "b", "c", "d"]
C = [
    [11 - D2, 9, 13, 9],
    [12, 2, 14, 12],
    [10, 12, D2 + 2, 5],
    [12, 3, 12, 13],
]


def reduce_matrix(M):
    M = [row[:] for row in M]
    r = 0
    for i in range(len(M)):
        fin = [x for x in M[i] if x < INF]
        if fin and min(fin) > 0:
            m = min(fin)
            r += m
            M[i] = [x - m if x < INF else x for x in M[i]]
    for j in range(len(M[0])):
        fin = [M[i][j] for i in range(len(M)) if M[i][j] < INF]
        if fin and min(fin) > 0:
            m = min(fin)
            r += m
            for i in range(len(M)):
                if M[i][j] < INF:
                    M[i][j] -= m
    return M, r


def bb_assignment(C):
    n = len(C)
    R0, r0 = reduce_matrix(C)
    nodes = {1: dict(id=1, parent=None, level=0, assign=(), M=R0, c=r0)}
    counter, live, expansions = 1, [1], []
    while live:
        live.sort(key=lambda k: (nodes[k]["c"], nodes[k]["id"]))
        e = live.pop(0)
        E = nodes[e]
        expansions.append(e)
        if E["level"] == n:
            return E, nodes, expansions
        i = E["level"]
        for j in range(n):
            a_ij = E["M"][i][j]
            if a_ij >= INF:
                continue
            M2 = [row[:] for row in E["M"]]
            for k in range(n):
                M2[i][k] = INF
                M2[k][j] = INF
            M2, r = reduce_matrix(M2)
            counter += 1
            nodes[counter] = dict(id=counter, parent=e, level=i + 1,
                                  assign=E["assign"] + (j,), M=M2, c=E["c"] + a_ij + r)
            live.append(counter)
    return None, nodes, expansions


leaf, nodes, exps = bb_assignment(C)
print("Branch and bound")
print("Assignment:", ", ".join(f"{ASSISTANTS[i]} to class {leaf['assign'][i] + 1}" for i in range(4)))
print("Total cost:", leaf["c"])
print("Nodes generated (including root):", len(nodes))
print("E-node order:", exps)
for k in sorted(nodes):
    nd = nodes[k]
    a = ", ".join(f"{ASSISTANTS[i]}{j + 1}" for i, j in enumerate(nd["assign"]))
    print(f"  node {k:>2}  parent {str(nd['parent']):>4}  assign [{a}]  c = {nd['c']}")
brute = min(sum(C[i][p[i]] for i in range(4)) for p in itertools.permutations(range(4)))
print("Brute force check (24 permutations):", brute, "\n")


def dp_assignment(C):
    n = len(C)
    f, choice = {(n, 0): 0}, {}
    for k in range(n - 1, -1, -1):
        for mask in range(1 << n):
            if bin(mask).count("1") != n - k:
                continue
            best, bj = None, None
            for j in range(n):
                if mask >> j & 1:
                    val = C[k][j] + f[(k + 1, mask & ~(1 << j))]
                    if best is None or val < best:
                        best, bj = val, j
            f[(k, mask)] = best
            choice[(k, mask)] = bj
    return f, choice


f, choice = dp_assignment(C)
full = (1 << 4) - 1
print("Dynamic programming: f(k, S), k = assistant index (a = 1 ... d = 4)")
for k in range(4):
    for mask in range(16):
        if bin(mask).count("1") != 4 - k:
            continue
        S = "{" + ",".join(str(j + 1) for j in range(4) if mask >> j & 1) + "}"
        jj = choice[(k, mask)]
        print(f"  k={k + 1} {ASSISTANTS[k]} S={S:14s} f={f[(k, mask)]:>3}  j*=class {jj + 1}")
mask, path = full, []
for k in range(4):
    j = choice[(k, mask)]
    path.append(j)
    mask &= ~(1 << j)
print("Reconstruction:", ", ".join(f"{ASSISTANTS[i]} to class {path[i] + 1}" for i in range(4)),
      "total", f[(0, full)], "\n")


# Soal 3
H = {"S": 12, "A": 10, "B": 15, "C": 8, "D": 14, "E": 5, "T": 0}


def graph_edges(d3):
    return [("S", "A", 5), ("S", "B", 9), ("A", "C", 3), ("A", "D", 11), ("C", "E", 4),
            ("C", "T", 11), ("E", "T", 6), ("B", "D", 10), ("D", "E", 11), ("B", "T", 2 * d3 + 4)]


def adjacency(d3):
    adj = {}
    for u, v, w in graph_edges(d3):
        adj.setdefault(u, []).append((v, w))
        adj.setdefault(v, []).append((u, w))
    for k in adj:
        adj[k].sort()
    return adj


def label(path, g, f=None):
    s = path[-1] + "".join(path[:-1])
    return f"{s}-{g}" if f is None else f"{s}-{g}-{f}"


def search(astar, d3=1, h_override=None):
    h = dict(H)
    if h_override is not None:
        h["B"] = h_override
    adj = adjacency(d3)
    cnt = itertools.count()
    agenda = [((h["S"] if astar else 0), 0, next(cnt), ("S",))]
    steps, expanded = [], 0
    while agenda:
        f, g, _, path = heapq.heappop(agenda)
        if path[-1] == "T":
            steps.append((label(path, g, f if astar else None), "goal",
                          [label(p, gg, ff if astar else None) for ff, gg, _, p in sorted(agenda)]))
            return steps, path, g, expanded
        expanded += 1
        for nxt, w in adj[path[-1]]:
            if nxt in path:
                continue
            g2 = g + w
            f2 = g2 + (h[nxt] if astar else 0)
            heapq.heappush(agenda, (f2, g2, next(cnt), path + (nxt,)))
        steps.append((label(path, g, f if astar else None), "",
                      [label(p, gg, ff if astar else None) for ff, gg, _, p in sorted(agenda)]))
    return steps, None, None, expanded


def shortest_to_T(src, adj):
    dist, pq = {src: 0}, [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, INF):
            continue
        for v, w in adj.get(u, []):
            if d + w < dist.get(v, INF):
                dist[v] = d + w
                heapq.heappush(pq, (d + w, v))
    return dist.get("T")


for name, astar in [("UCS", False), ("A*", True)]:
    steps, path, cost, expanded = search(astar)
    print(f"{name}")
    for i, (e, tag, agenda) in enumerate(steps, 1):
        print(f"  {i}. E-node {e}  {tag}  agenda: {', '.join(agenda) if agenda else '(empty)'}")
    print(f"  route {'-'.join(path)}, cost {cost}, expanded {expanded}\n")

adj1 = adjacency(D3)
print("Actual distances h* to T (d3 = 1)")
for n in "SABCDET":
    hs = shortest_to_T(n, adj1)
    print(f"  {n}: h = {H[n]:>2}, h* = {hs:>2}, {'admissible' if H[n] <= hs else 'NOT admissible'}")
dist_without_tol = shortest_to_T("B", {k: [(v, w) for v, w in vs if {k, v} != {"B", "T"}]
                                       for k, vs in adj1.items()})
print("  distance B to T without the tol:", dist_without_tol, "\n")

print("Proposed h(B) = 4: A* for d3 = 0..9")
for d3 in range(10):
    _, path, cost, expanded = search(True, d3=d3, h_override=4)
    print(f"  d3={d3}  tol={2 * d3 + 4:>2}  route {'-'.join(path)}  cost {cost}  expanded {expanded}")
print()


# Soal 4
V = ["ALG", "BD", "KAL", "FIS", "WEB"]
EDGES4 = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
adj4 = [set() for _ in V]
for u, v in EDGES4:
    adj4[u].add(v)
    adj4[v].add(u)


def is_independent(mask):
    vs = [i for i in range(len(V)) if mask >> i & 1]
    return all(v not in adj4[u] for u, v in itertools.combinations(vs, 2))


F4, DEC4, transitions = {0: 0}, {}, 0
for mask in range(1, 1 << len(V)):
    low = (mask & -mask).bit_length() - 1
    best, best_I, sub = None, None, mask
    while sub:
        if sub >> low & 1 and is_independent(sub):
            transitions += 1
            val = 1 + F4[mask & ~sub]
            if best is None or val < best:
                best, best_I = val, sub
        sub = (sub - 1) & mask
    F4[mask], DEC4[mask] = best, best_I

print("Graph coloring by dynamic programming (data mainan)")
for mask in sorted(range(1, 1 << len(V)), key=lambda m: (bin(m).count("1"), m)):
    S = "{" + ", ".join(V[i] for i in range(len(V)) if mask >> i & 1) + "}"
    I = "{" + ", ".join(V[i] for i in range(len(V)) if DEC4[mask] >> i & 1) + "}"
    print(f"  {S:30s} f = {F4[mask]}  I* = {I}")
print("chromatic number f(V) =", F4[(1 << len(V)) - 1], "transitions evaluated:", transitions)
mask, slot = (1 << len(V)) - 1, 1
while mask:
    I = DEC4[mask]
    print(f"  slot {slot}: " + ", ".join(V[i] for i in range(len(V)) if I >> i & 1))
    mask &= ~I
    slot += 1
