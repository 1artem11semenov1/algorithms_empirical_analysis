import math

def floyd_warshall_matrix(matrix):
    V = len(matrix)
    INF = math.inf

    dist = [row[:] for row in matrix]

    next_node = [[None] * V for _ in range(V)]
    for i in range(V):
        for j in range(V):
            if i == j:
                next_node[i][j] = i
            elif dist[i][j] != INF:
                next_node[i][j] = j

    for k in range(V):
        dk = dist[k]
        for i in range(V):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            ni = next_node[i]
            for j in range(V):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
                    ni[j] = ni[k]

    return dist, next_node


def floyd_warshall_adjlist(adjacency_list):
    INF = math.inf

    vertices = list(adjacency_list.keys())
    index = {v: idx for idx, v in enumerate(vertices)}
    V = len(vertices)

    dist = [dict() for _ in range(V)]
    next_node = [dict() for _ in range(V)]

    for i, u in enumerate(vertices):
        dist[i][i] = 0
        next_node[i][i] = u
        for v, w in adjacency_list[u].items():
            j = index[v]
            if w < dist[i].get(j, INF):
                dist[i][j] = w
                next_node[i][j] = v

    for k in range(V):
        dk = dist[k]
        if not dk:
            continue
        for i in range(V):
            dik = dist[i].get(k, INF)
            if dik == INF:
                continue
            di = dist[i]
            ni = next_node[i]
            nk_i = ni[k]
            for j, dkj in dk.items():
                nd = dik + dkj
                if nd < di.get(j, INF):
                    di[j] = nd
                    ni[j] = nk_i

    return dist, next_node
