import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/036_maxSumOfThreeSubarrays.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_036_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.maxSumOfThreeSubarrays([1,2,1,2,6,7,5,1], 2) == [0,3,5]

def test_equal_windows_lexicographic():
    s = load_solution()
    assert s.maxSumOfThreeSubarrays([1,2,1,2,1,2,1,2,1], 2) == [0,2,4]

def test_small_valid_case():
    s = load_solution()
    assert s.maxSumOfThreeSubarrays([4,3,2,1,5,6], 1) == [0,4,5]
