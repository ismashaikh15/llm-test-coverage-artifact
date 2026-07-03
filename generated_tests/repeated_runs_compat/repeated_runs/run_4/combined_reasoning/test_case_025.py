import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/025_circularArrayLoop.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_025_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_valid_and_invalid_core_cases():
    s = load_solution()
    assert s.circularArrayLoop([2,-1,1,2,2]) is True
    assert s.circularArrayLoop([-1,2]) is False

def test_boundary_and_direction_cases():
    s = load_solution()
    assert s.circularArrayLoop([1]) is False
    assert s.circularArrayLoop([-2,-3,-9]) is False

def test_all_forward_cycle():
    s = load_solution()
    assert s.circularArrayLoop([1,1,1,1]) is True
