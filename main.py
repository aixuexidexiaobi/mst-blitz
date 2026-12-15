import os


def kruskal(n, us, vs, ws, order):
    p = list(range(n))
    s = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        if u == v:
            continue
        ru = p[u]
        if ru != u:
            while p[ru] != ru:
                p[ru] = p[p[ru]]
                ru = p[ru]
            p[u] = ru
        rv = p[v]
        if rv != v:
            while p[rv] != rv:
                p[rv] = p[p[rv]]
                rv = p[rv]
            p[v] = rv
        if ru != rv:
            if s[ru] < s[rv]:
                ru, rv = rv, ru
            p[rv] = ru
            s[ru] += s[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def solve(data):
    ints = list(map(int, data.split()))
    n = ints[0]
    m = ints[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    body = ints[2:]
    us = body[0::3]
    vs = body[1::3]
    ws = body[2::3]
    if n <= 2000 and m >= (n * n) // 8:
        # Dense Prim on a min-weight matrix: O(n^2 + m), no heap, no sort.
        INF = 1 << 62
        mat = [[INF] * n for _ in range(n)]
        for u, v, w in zip(us, vs, ws):
            if u != v:
                row_u = mat[u]
                if w < row_u[v]:
                    row_u[v] = w
                    mat[v][u] = w
        dist = mat[0][:]
        dist[0] = INF
        used = bytearray(n)
        used[0] = 1
        total = 0
        for _ in range(n - 1):
            pick = dist.index(min(dist))
            best = dist[pick]
            if best == INF:
                return -1
            total += best
            used[pick] = 1
            dist[pick] = INF
            row = mat[pick]
            dist = [d if (u or d < r) else r for d, r, u in zip(dist, row, used)]
        return total
    mx = max(ws) if ws else 0
    if mx <= 4096:
        # Counting sort by weight, then Kruskal bucket by bucket.
        buckets = [[] for _ in range(mx + 1)]
        for u, v, w in zip(us, vs, ws):
            if u != v:
                buckets[w].append((u << 16) | v)
        p = list(range(n))
        s = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, bucket in enumerate(buckets):
            for key in bucket:
                u = key >> 16
                v = key & 65535
                ru = p[u]
                if ru != u:
                    while p[ru] != ru:
                        p[ru] = p[p[ru]]
                        ru = p[ru]
                    p[u] = ru
                rv = p[v]
                if rv != v:
                    while p[rv] != rv:
                        p[rv] = p[p[rv]]
                        rv = p[rv]
                    p[v] = rv
                if ru != rv:
                    if s[ru] < s[rv]:
                        ru, rv = rv, ru
                    p[rv] = ru
                    s[ru] += s[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        return total
        return -1
    order = sorted(range(m), key=ws.__getitem__)
    return kruskal(n, us, vs, ws, order)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(ans) + "\n")


main()
