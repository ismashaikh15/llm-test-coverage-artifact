import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/001_findMedianSortedArrays.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_001_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_even_total_boundary_partition():
    s = load_solution()
    assert s.findMedianSortedArrays([1, 2], [3, 4]) == 2.5


def test_odd_total_boundary_partition():
    s = load_solution()
    assert s.findMedianSortedArrays([1, 3], [2]) == 2


def test_negative_values():
    s = load_solution()
    assert s.findMedianSortedArrays([-5, -3, -1], [-2]) == -2.5

def test_very_unbalanced_arrays():
    s = load_solution()
    assert s.findMedianSortedArrays([1], [2, 3, 4, 5, 6]) == 3.5
