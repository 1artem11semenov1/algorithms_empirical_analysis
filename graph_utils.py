import random
import math


'''
списки смежности без весов для алгоритма Косарайю
'''
def generate_random_graph(V, E):
    # Проверка на максимально возможное количество рёбер
    max_edges = V * (V - 1)
    
    if E > max_edges:
        raise ValueError(f"Слишком много рёбер для {V} вершин. Максимум: {max_edges}")
    
    adjacency_list = {i: [] for i in range(V)}
    
    edges_added = 0
    
    while edges_added < E:
        u = random.randint(0, V - 1)
        v = random.randint(0, V - 1)
        
        # Исключаем петли и дублированные рёбра
        if (u==v) or (v in adjacency_list[u]):
            continue
        
        adjacency_list[u].append(v)
        
        edges_added += 1
    
    return adjacency_list


'''
списки смежности с весами для алгоритма Флойда-Уоршелла
'''
def generate_random_graph_adj_with_weight(V, E, min_weight=1, max_weight=10, directed=True):
    if min_weight > max_weight:
        raise ValueError("min_weight не может быть больше max_weight")

    max_edges = V * (V - 1) if directed else V * (V - 1) // 2
    if E > max_edges:
        kind = "ориентированного" if directed else "неориентированного"
        raise ValueError(
            f"Слишком много рёбер для {kind} графа на {V} вершинах. "
            f"Максимум: {max_edges}"
        )

    adjacency_list = {i: {} for i in range(V)}
    edges = []
    edges_added = 0

    # Чтобы не зациклиться при E, близком к максимуму, ограничиваем попытки
    max_attempts = max(1000, 20 * E)
    attempts = 0

    while edges_added < E:
        attempts += 1
        if attempts > max_attempts:
            # Fallback: добираем оставшиеся рёбра детерминированным перебором
            for u in range(V):
                for v in range(V):
                    if edges_added >= E:
                        break
                    if u == v:
                        continue
                    if not directed and u > v:
                        continue
                    if v in adjacency_list[u]:
                        continue
                    w = random.randint(min_weight, max_weight)
                    adjacency_list[u][v] = w
                    edges.append((u, v, w))
                    if not directed:
                        adjacency_list[v][u] = w
                    edges_added += 1
                if edges_added >= E:
                    break
            break

        u = random.randint(0, V - 1)
        v = random.randint(0, V - 1)

        if u == v:
            continue
        if v in adjacency_list[u]:
            continue
        if not directed and u in adjacency_list[v]:
            continue

        w = random.randint(min_weight, max_weight)
        adjacency_list[u][v] = w
        edges.append((u, v, w))
        if not directed:
            adjacency_list[v][u] = w
        edges_added += 1

    return adjacency_list, edges


'''
матрица смежности с весами для алгоритма Флойда-Уоршела
'''
def generate_random_graph_matrix_with_weight(V, E, min_weight=1, max_weight=10, directed=True):
    _, edges = generate_random_graph_adj_with_weight(V, E, min_weight, max_weight, directed)
    return graph_to_adj_matrix(V, edges, directed)

def graph_to_adj_matrix(V, edges, directed=True):
    INF = math.inf
    matrix = [[INF] * V for _ in range(V)]
    for i in range(V):
        matrix[i][i] = 0

    for u, v, w in edges:
        if w < matrix[u][v]:
            matrix[u][v] = w
        if not directed and w < matrix[v][u]:
            matrix[v][u] = w

    return matrix


def adj_list_to_edges(adjacency_list):
    return [(u, v, w) for u, nbrs in adjacency_list.items() for v, w in nbrs.items()]


def adj_matrix_to_edges(matrix):
    V = len(matrix)
    edges = []
    for u in range(V):
        for v in range(V):
            if u != v and matrix[u][v] != math.inf:
                edges.append((u, v, matrix[u][v]))
    return edges