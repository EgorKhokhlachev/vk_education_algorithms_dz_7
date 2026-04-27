def find_cycle(Node,father,cache,graph):
    if Node in cache:
        return "Yes"
    if Node not in cache:
        cache[Node] = 1
    for i in graph[Node]:
        if i != father:
            if find_cycle(i,Node,cache,graph) == "Yes":
                return "Yes"
        if i == Node:
            return "Yes"
    return "No"


def is_tree(graph):
    cache = {}
    k = find_cycle(0,0,cache,graph)
    if k == "No" and len(cache) == len(graph):
        return "tree"
    return "not_tree"



if __name__ == "__main__":
    graph = []
    graph.append([1,2])
    graph.append([0])
    graph.append([0,3])
    graph.append([2,5,4])
    graph.append([3])
    graph.append([3])
    print(is_tree(graph))
