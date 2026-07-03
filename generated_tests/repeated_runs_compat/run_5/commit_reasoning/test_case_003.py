import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/003_threeSum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_003_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(result):
    return sorted(sorted(x) for x in result)

def test_skip_duplicate_left_values():
    s = load_solution()
    assert normalize(s.threeSum([-1, -1, 0, 1])) == [[-1, 0, 1]]

def test_skip_duplicate_right_values():
    s = load_solution()
    assert normalize(s.threeSum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]

def test_zero_triplet_once_only():
    s = load_solution()
    assert normalize(s.threeSum([0, 0, 0, 0])) == [[0, 0, 0]]

def test_negative_positive_balance():
    s = load_solution()
    assert normalize(s.threeSum([-4, -2, -2, 0, 2, 2, 4])) == [[-4, 0, 4], [-4, 2, 2], [-2, -2, 4], [-2, 0, 2]]
