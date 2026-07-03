import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/001_findMedianSortedArrays.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_001_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_odd_case():
    s = load_solution()
    assert s.findMedianSortedArrays([1, 3], [2]) == 2

def test_standard_even_case():
    s = load_solution()
    assert s.findMedianSortedArrays([1, 2], [3, 4]) == 2.5

def test_one_empty_array():
    s = load_solution()
    assert s.findMedianSortedArrays([], [1]) == 1
