import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/016_countRangeSum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_016_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.countRangeSum([-2, 5, -1], -2, 2) == 3

def test_single_zero_in_range():
    s = load_solution()
    assert s.countRangeSum([0], 0, 0) == 1

def test_no_valid_ranges():
    s = load_solution()
    assert s.countRangeSum([1, 2, 3], 10, 20) == 0
