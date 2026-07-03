import importlib.util
from pathlib import Path

def load_solution():
    source = Path("selected_data/testeval_behavior_50/049_numBusesToDestination.py")
    spec = importlib.util.spec_from_file_location("source_049", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_source_equals_target_requires_zero_buses():
    sol = load_solution()
    assert sol.numBusesToDestination([[1, 2, 3]], 2, 2) == 0

def test_one_transfer_example():
    sol = load_solution()
    routes = [[1, 2, 7], [3, 6, 7]]
    assert sol.numBusesToDestination(routes, 1, 6) == 2

def test_unreachable_target():
    sol = load_solution()
    routes = [[1, 2, 3], [4, 5, 6]]
    assert sol.numBusesToDestination(routes, 1, 6) == -1

def test_direct_route_one_bus():
    sol = load_solution()
    routes = [[1, 5, 9], [2, 3, 4]]
    assert sol.numBusesToDestination(routes, 1, 9) == 1

def test_multiple_transfers_shortest_path():
    sol = load_solution()
    routes = [[1, 2, 3], [3, 4, 5], [5, 6, 7], [7, 8, 9]]
    assert sol.numBusesToDestination(routes, 1, 9) == 4
