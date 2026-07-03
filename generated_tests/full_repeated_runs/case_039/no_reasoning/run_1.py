import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/039_countPalindromicSubsequences.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_039_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.countPalindromicSubsequences("bccb") == 6

def test_unique_letters():
    s = load_solution()
    assert s.countPalindromicSubsequences("abcd") == 4

def test_repeated_same_letter():
    s = load_solution()
    assert s.countPalindromicSubsequences("aaa") == 3
