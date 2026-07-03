import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/001_findMedianSortedArrays.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_001_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_swap_branch_when_first_array_longer():
    s = load_solution()
    assert s.findMedianSortedArrays([3, 4], [1, 2]) == 2.5

def test_even_length_return_branch():
    s = load_solution()
    assert s.findMedianSortedArrays([1, 2], [3, 4]) == 2.5

def test_odd_length_return_branch():
    s = load_solution()
    assert s.findMedianSortedArrays([1, 3], [2]) == 2

def test_left_partition_moves_right():
    s = load_solution()
    assert s.findMedianSortedArrays([1, 2], [3, 4, 5]) == 3
