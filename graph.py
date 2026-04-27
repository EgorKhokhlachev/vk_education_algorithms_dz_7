def solution_g(graph):
    if not graph:
        return "True"
    n = len(graph)
    color = {}
    for start in range(n):
        if start not in color:
            color[start] = 1
            stack = [start]
            while stack:
                v = stack.pop()
                for u in graph[v]:
                    if u in color:
                        if color[u] == color[v]:
                            return "False"
                    else:
                        color[u] = 1 - color[v]
                        stack.append(u)
    return "True"

# Двудольный граф (квадрат)
graph = [[1,3], [0,2], [1,3], [0,2]]
print(solution_g(graph))  # "True"

# Не двудольный (треугольник)
graph = [[1,2], [0,2], [0,1]]
print(solution_g(graph))  # "False"

# Пустой граф
graph = []
print(solution_g(graph))  # "True"