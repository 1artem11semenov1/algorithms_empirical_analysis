def reverse_graph(graphInput):
    graph = []
    i = 0
    for i in range(len(graphInput)):
        graph.append([])
        for j in range(len(graphInput[i])):
            graph[i].append(graphInput[i][j])

    rewrited = []
    for i in range(len(graph)):
        rewrited.append([])
    
    for i in range(0, len(graph)):
        toDel = []
        for j in range(len(graph[i])):
            if graph[i][j]!=i and graph[i][j] not in rewrited[i]:
                tmp = graph[i][j]
                if (i not in graph[tmp]):
                    graph[tmp].append(i)
                    rewrited[tmp].append(i)
                    toDel.append(tmp)
        for el in toDel:
            graph[i].remove(el)
    return graph
                     

used = []
order = []
component = []

def dfs1(graph, v):
    used[v] = True
    for i in range(len(graph[v])):
        if not used[graph[v][i]]:
            dfs1(graph, graph[v][i])
    order.append(v)

def dfs2(graph, v):
    used[v] = True
    component.append(v)
    for i in range(len(graph[v])):
        if not used[graph[v][i]]:
            dfs2(graph, graph[v][i])

def kosaraju(graph):
    reversedGraph = reverse_graph(graph)

    components = []

    for i in range(len(graph)):
        used.append(False)
    for i in range(len(graph)):
        if not used[i]:
            dfs1(graph, i)

    for i in range(len(graph)):
        used[i] = False
    for i in range(len(graph)):
        v = order[len(graph) - 1 - i]
        if not used[v]:
            dfs2(reversedGraph, v)
            curComponent = []
            for n in component:
                curComponent.append(n)
            components.append(curComponent)
            component.clear()
    
    return components
