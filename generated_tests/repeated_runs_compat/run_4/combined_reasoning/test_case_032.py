import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/032_findNumberOfLIS.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_032_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_equal_and_monotonic_cases():
    s = load_solution()
    assert s.findNumberOfLIS([1,3,5,4,7]) == 2
    assert s.findNumberOfLIS([2,2,2,2,2]) == 5
    assert s.findNumberOfLIS([1,2,3,4]) == 1

def test_decreasing_and_complex_cases():
    s = load_solution()
    assert s.findNumberOfLIS([4,3,2,1]) == 4
    assert s.findNumberOfLIS([1,2,4,3,5,4,7,2]) == 3
