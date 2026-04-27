import pytest
from graph import solution_g
from is_tree import find_cycle, is_tree
from cycle import is_cycle,solution


def test():
    graph = [[1,3], [0,2], [1,3], [0,2]]
    assert solution_g(graph) == "True"

    graph = [[1,2], [0,2], [0,1]]
    assert solution_g(graph) == "False"

    graph = [[1,2], [0], [0,3], [2,5,4], [3], [3]]
    assert is_tree(graph) == "tree"

    graph = [[1,2],[0],[0,3],[2,5,4],[3],[3]]
    assert solution(graph) == "No"

    graph = [[1,2],[0,2],[0,1]]
    assert solution(graph) == "cycle"