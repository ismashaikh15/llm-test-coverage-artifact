import importlib.util
from pathlib import Path

def load_solution():
    source = Path("selected_data/testeval_behavior_50/048_splitArraySameAverage.py")
    spec = importlib.util.spec_from_file_location("source_048", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_known_true_example():
    sol = load_solution()
    assert sol.splitArraySameAverage([1, 2, 3, 4, 5, 6, 7, 8]) is True

def test_two_numbers_false():
    sol = load_solution()
    assert sol.splitArraySameAverage([3, 1]) is False

def test_duplicate_values_true():
    sol = load_solution()
    assert sol.splitArraySameAverage([5, 5, 5, 5]) is True

def test_no_valid_split_false():
    sol = load_solution()
    assert sol.splitArraySameAverage([1, 2]) is False

def test_small_valid_subset_true():
    sol = load_solution()
    assert sol.splitArraySameAverage([2, 0, 5, 6, 16, 12, 15, 12, 4]) is True
