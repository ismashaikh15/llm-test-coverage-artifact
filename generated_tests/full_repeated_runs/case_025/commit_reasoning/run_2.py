import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/025_circularArrayLoop.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_025_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_detects_valid_cycle_regression():
    s = load_solution()
    assert s.circularArrayLoop([2,-1,1,2,2]) is True

def test_rejects_direction_change_regression():
    s = load_solution()
    assert s.circularArrayLoop([-1,2]) is False

def test_rejects_single_element_cycle_regression():
    s = load_solution()
    assert s.circularArrayLoop([1]) is False

def test_detects_backward_cycle():
    s = load_solution()
    assert s.circularArrayLoop([-2,-3,-9]) is False
