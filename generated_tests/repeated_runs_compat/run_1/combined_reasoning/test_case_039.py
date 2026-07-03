import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/039_countPalindromicSubsequences.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_039_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_and_small_cases():
    s = load_solution()
    assert s.countPalindromicSubsequences("bccb") == 6
    assert s.countPalindromicSubsequences("a") == 1

def test_repeated_and_mixed_cases():
    s = load_solution()
    assert s.countPalindromicSubsequences("aaa") == 3
    assert s.countPalindromicSubsequences("aba") == 4
