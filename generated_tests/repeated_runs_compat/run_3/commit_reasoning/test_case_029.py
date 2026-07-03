import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/029_findUnsortedSubarray.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_029_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_detects_left_and_right_boundaries():
    s = load_solution()
    assert s.findUnsortedSubarray([2,6,4,8,10,9,15]) == 5

def test_sorted_array_returns_zero():
    s = load_solution()
    assert s.findUnsortedSubarray([1,2,3,4]) == 0


def test_duplicate_boundary_regression():
    s = load_solution()
    assert s.findUnsortedSubarray([1,3,2,2,2]) == 4


def test_fully_unsorted_regression():
    s = load_solution()
    assert s.findUnsortedSubarray([5,4,3,2,1]) == 5
