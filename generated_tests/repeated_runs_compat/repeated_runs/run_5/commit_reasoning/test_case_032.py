import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/032_findNumberOfLIS.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_032_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_updates_length_and_count_regression():
    s = load_solution()
    assert s.findNumberOfLIS([1,3,5,4,7]) == 2

def test_equal_values_count_regression():
    s = load_solution()
    assert s.findNumberOfLIS([2,2,2,2,2]) == 5

def test_single_increasing_path_regression():
    s = load_solution()
    assert s.findNumberOfLIS([1,2,4,3,5,4,7,2]) == 3

def test_decreasing_values_regression():
    s = load_solution()
    assert s.findNumberOfLIS([5,4,3,2,1]) == 5
