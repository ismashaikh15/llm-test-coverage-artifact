import importlib.util
from pathlib import Path

def load_solution():
    source = Path("selected_data/testeval_behavior_50/046_findCheapestPrice.py")
    spec = importlib.util.spec_from_file_location("source_046", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_direct_flight_within_zero_stops():
    sol = load_solution()
    n = 3
    flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    assert sol.findCheapestPrice(n, flights, 0, 2, 0) == 500

def test_cheaper_route_with_one_stop():
    sol = load_solution()
    n = 3
    flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    assert sol.findCheapestPrice(n, flights, 0, 2, 1) == 200

def test_unreachable_due_to_stop_limit():
    sol = load_solution()
    n = 4
    flights = [[0, 1, 100], [1, 2, 100], [2, 3, 100]]
    assert sol.findCheapestPrice(n, flights, 0, 3, 1) == -1

def test_choose_cheapest_among_multiple_valid_paths():
    sol = load_solution()
    n = 5
    flights = [
        [0, 1, 100],
        [1, 4, 100],
        [0, 2, 50],
        [2, 3, 50],
        [3, 4, 50],
        [0, 4, 500],
    ]
    assert sol.findCheapestPrice(n, flights, 0, 4, 2) == 150
