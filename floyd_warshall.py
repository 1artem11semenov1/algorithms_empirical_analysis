import math
from collections import defaultdict

def floyd_warshall_matrix(n, edges, directed=True):
    INF = math.inf
    dist = [[INF] * n for _ in range(n)]
    next_node = [[None] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0
        next_node[i][i] = i

    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            next_node[u][v] = v
        if not directed and w < dist[v][u]:
            dist[v][u] = w
            next_node[v][u] = u

    # Основной тройной цикл
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            ni = next_node[i]
            for j in range(n):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
                    ni[j] = ni[k]

    return dist, next_node

def reconstruct_path(next_node, u, v):
    if next_node[u][v] is None:
        return None
    path = [u]
    while u != v:
        u = next_node[u][v]
        path.append(u)
    return path


def floyd_warshall_adjlist(n, edges, directed=True):
    INF = math.inf
    adj = defaultdict(dict)

    for u, v, w in edges:
        if v not in adj[u] or w < adj[u][v]:
            adj[u][v] = w
        if not directed:
            if u not in adj[v] or w < adj[v][u]:
                adj[v][u] = w

    dist = [dict() for _ in range(n)]
    next_node = [dict() for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
        next_node[i][i] = i
    for u in adj:
        for v, w in adj[u].items():
            if w < dist[u].get(v, INF):
                dist[u][v] = w
                next_node[u][v] = v

    for k in range(n):
        dk = dist[k]
        if not dk:
            continue
        
        for i in range(n):
            dik = dist[i].get(k, INF)
            if dik == INF:
                continue
            di = dist[i]
            ni = next_node[i]
            
            for j, dkj in dk.items():
                nd = dik + dkj
                if nd < di.get(j, INF):
                    di[j] = nd
                    ni[j] = ni[k]

    return dist, next_node


def reconstruct_path_adjlist(next_node, u, v):
    if v not in next_node[u]:
        return None
    path = [u]
    while u != v:
        u = next_node[u][v]
        path.append(u)
    return path