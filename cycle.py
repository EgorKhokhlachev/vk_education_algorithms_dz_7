def is_cycle(Node,father,cache,graph):
    if Node in cache:
        return "cycle"
    if Node not in cache:
        cache[Node] = "Was"
    for i in graph[Node]:
        if i == Node:
            return "cycle"
        if i != father:
            if is_cycle(i,Node,cache,graph) == "cycle":
                return "cycle"
    return "No"

def solution(graph):
    cache = {}
    for i in range(len(graph)):
        if is_cycle(i,i,cache,graph) == "cycle":
            return "cycle"
        cache.clear()
    return "No"

if __name__ == '__main__':
    n = 5 # число вершин
    graph = []
    graph.append([1,2])
    graph.append([0])
    graph.append([0,3])
    graph.append([2,5,4])
    graph.append([3])
    graph.append([3])
    print(solution(graph))

    graph = []

    graph.append([1,2])
    graph.append([0,2])
    graph.append([0,1])
    print(solution(graph,))

    # для корректной работы с несвязными графами нужно вызваться от всех вершин



