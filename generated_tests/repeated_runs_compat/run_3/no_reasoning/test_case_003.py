import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/003_threeSum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_003_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(result):
    return sorted(sorted(x) for x in result)

def test_standard_case():
    s = load_solution()
    assert normalize(s.threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]

def test_no_triplets():
    s = load_solution()
    assert s.threeSum([1, 2, -2, -1]) == []

def test_all_zeroes():
    s = load_solution()
    assert normalize(s.threeSum([0, 0, 0])) == [[0, 0, 0]]
