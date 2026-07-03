import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "034_findRedundantDirectedConnection.py"

    spec = importlib.util.spec_from_file_location("solution_034", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_cycle_without_two_parents():
    solution = solution_module.Solution()
    edges = [[1, 2], [2, 3], [3, 1]]
    assert solution.findRedundantDirectedConnection(edges) == [3, 1]


def test_node_with_two_parents_no_cycle_returns_later_edge():
    solution = solution_module.Solution()
    edges = [[1, 2], [1, 3], [2, 3]]
    assert solution.findRedundantDirectedConnection(edges) == [2, 3]


def test_node_with_two_parents_and_cycle_returns_earlier_parent_edge():
    solution = solution_module.Solution()
    edges = [[2, 1], [3, 1], [4, 2], [1, 4]]
    assert solution.findRedundantDirectedConnection(edges) == [2, 1]


def test_larger_cycle_case():
    solution = solution_module.Solution()
    edges = [[1, 2], [2, 3], [3, 4], [4, 1], [1, 5]]
    assert solution.findRedundantDirectedConnection(edges) == [4, 1]


def test_two_parents_larger_tree():
    solution = solution_module.Solution()
    edges = [[1, 2], [2, 3], [3, 4], [1, 4], [4, 5]]
    assert solution.findRedundantDirectedConnection(edges) == [1, 4]
