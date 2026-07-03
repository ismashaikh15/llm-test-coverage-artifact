import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/016_countRangeSum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_016_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_merge_count_standard_regression():
    s = load_solution()
    assert s.countRangeSum([-2, 5, -1], -2, 2) == 3

def test_zero_prefix_regression():
    s = load_solution()
    assert s.countRangeSum([0, 0], 0, 0) == 3

def test_negative_lower_upper_regression():
    s = load_solution()
    assert s.countRangeSum([-1, -1], -2, -1) == 3

def test_boundary_exact_sum_regression():
    s = load_solution()
    assert s.countRangeSum([1, -1], 0, 0) == 1
