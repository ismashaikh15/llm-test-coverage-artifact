import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/016_countRangeSum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_016_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_and_zero_cases():
    s = load_solution()
    assert s.countRangeSum([-2, 5, -1], -2, 2) == 3
    assert s.countRangeSum([0], 0, 0) == 1
    assert s.countRangeSum([0, 0], 0, 0) == 3

def test_negative_range_cases():
    s = load_solution()
    assert s.countRangeSum([-3, -2, -1], -3, -1) == 4
    assert s.countRangeSum([-1, -1], -2, -1) == 3

def test_no_valid_range():
    s = load_solution()
    assert s.countRangeSum([1, 2, 3], 10, 20) == 0
