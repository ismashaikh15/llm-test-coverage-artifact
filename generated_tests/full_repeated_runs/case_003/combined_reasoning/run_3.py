import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/003_threeSum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_003_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(result):
    return sorted(sorted(x) for x in result)

def test_standard_and_duplicates():
    s = load_solution()
    assert normalize(s.threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]

def test_duplicate_zero_triplet():
    s = load_solution()
    assert normalize(s.threeSum([0, 0, 0, 0])) == [[0, 0, 0]]

def test_no_solution_paths():
    s = load_solution()
    assert s.threeSum([1, 2, 3]) == []
    assert s.threeSum([]) == []

def test_multiple_duplicate_skips():
    s = load_solution()
    assert normalize(s.threeSum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]
