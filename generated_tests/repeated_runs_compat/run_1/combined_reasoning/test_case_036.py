import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/036_maxSumOfThreeSubarrays.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_036_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_tie_and_k_one_cases():
    s = load_solution()
    assert s.maxSumOfThreeSubarrays([1,2,1,2,6,7,5,1], 2) == [0,3,5]
    assert s.maxSumOfThreeSubarrays([1,2,1,2,1,2,1,2,1], 2) == [0,2,4]
    assert s.maxSumOfThreeSubarrays([9,1,8,1,7], 1) == [0,2,4]

def test_non_overlapping_case():
    s = load_solution()
    assert s.maxSumOfThreeSubarrays([5,5,1,5,5,1,5,5], 2) == [0,3,6]
