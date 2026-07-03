import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/039_countPalindromicSubsequences.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_039_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_duplicate_palindrome_count_regression():
    s = load_solution()
    assert s.countPalindromicSubsequences("bccb") == 6

def test_single_character_regression():
    s = load_solution()
    assert s.countPalindromicSubsequences("a") == 1

def test_all_same_character_regression():
    s = load_solution()
    assert s.countPalindromicSubsequences("aaa") == 3

def test_two_matching_ends_regression():
    s = load_solution()
    assert s.countPalindromicSubsequences("aba") == 4
