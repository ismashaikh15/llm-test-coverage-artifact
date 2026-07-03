import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/041_networkDelayTime.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_041_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.networkDelayTime([[2,1,1],[2,3,1],[3,4,1]], 4, 2) == 2

def test_unreachable_node():
    s = load_solution()
    assert s.networkDelayTime([[1,2,1]], 2, 2) == -1

def test_indirect_shorter_path():
    s = load_solution()
    assert s.networkDelayTime([[1,2,5],[1,3,1],[3,2,1]], 3, 1) == 2

def test_single_node():
    s = load_solution()
    assert s.networkDelayTime([], 1, 1) == 0
