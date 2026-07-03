import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/003_threeSum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_003_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(result):
    return sorted(sorted(x) for x in result)

def test_duplicates_are_removed():
    s = load_solution()
    assert normalize(s.threeSum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]

def test_multiple_possible_triplets():
    s = load_solution()
    assert normalize(s.threeSum([-4, -1, -1, 0, 1, 2])) == [[-1, -1, 2], [-1, 0, 1]]

def test_too_short_input():
    s = load_solution()
    assert s.threeSum([0, 1]) == []

def test_all_positive_numbers():
    s = load_solution()
    assert s.threeSum([1, 2, 3, 4]) == []
