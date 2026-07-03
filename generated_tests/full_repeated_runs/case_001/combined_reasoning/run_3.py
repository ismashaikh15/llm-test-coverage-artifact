import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/001_findMedianSortedArrays.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_001_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_covers_swap_and_even_branch():
    s = load_solution()
    assert s.findMedianSortedArrays([3, 4], [1, 2]) == 2.5

def test_covers_odd_branch():
    s = load_solution()
    assert s.findMedianSortedArrays([1, 3], [2]) == 2

def test_covers_empty_left_boundary():
    s = load_solution()
    assert s.findMedianSortedArrays([], [1, 2, 3, 4]) == 2.5

def test_covers_negative_and_partition_adjustment():
    s = load_solution()
    assert s.findMedianSortedArrays([-10, -5, -1], [-6, -4]) == -5
