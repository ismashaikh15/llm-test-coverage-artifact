import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "041_networkDelayTime.py"

    spec = importlib.util.spec_from_file_location("solution_041", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_example_reachable_network():
    solution = solution_module.Solution()
    times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
    assert solution.networkDelayTime(times, 4, 2) == 2


def test_single_node_no_edges():
    solution = solution_module.Solution()
    assert solution.networkDelayTime([], 1, 1) == 0


def test_unreachable_node_returns_negative_one():
    solution = solution_module.Solution()
    times = [[1, 2, 1]]
    assert solution.networkDelayTime(times, 3, 1) == -1


def test_shorter_path_chosen_over_direct_path():
    solution = solution_module.Solution()
    times = [[1, 2, 5], [1, 3, 1], [3, 2, 1]]
    assert solution.networkDelayTime(times, 3, 1) == 2


def test_cycle_does_not_break_dijkstra():
    solution = solution_module.Solution()
    times = [[1, 2, 1], [2, 3, 2], [3, 1, 4]]
    assert solution.networkDelayTime(times, 3, 1) == 3


def test_multiple_edges_choose_best_delay():
    solution = solution_module.Solution()
    times = [[1, 2, 10], [1, 2, 1], [2, 3, 1]]
    assert solution.networkDelayTime(times, 3, 1) == 2
