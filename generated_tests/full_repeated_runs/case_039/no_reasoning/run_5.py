import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "039_countPalindromicSubsequences.py"

    spec = importlib.util.spec_from_file_location("solution_039", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_single_character_string():
    solution = solution_module.Solution()
    assert solution.countPalindromicSubsequences("a") == 1


def test_two_different_characters():
    solution = solution_module.Solution()
    assert solution.countPalindromicSubsequences("ab") == 2


def test_two_same_characters():
    solution = solution_module.Solution()
    assert solution.countPalindromicSubsequences("aa") == 2


def test_example_bccb():
    solution = solution_module.Solution()
    assert solution.countPalindromicSubsequences("bccb") == 6


def test_repeated_same_character_string():
    solution = solution_module.Solution()
    assert solution.countPalindromicSubsequences("aaaa") == 4


def test_mixed_palindromic_string():
    solution = solution_module.Solution()
    assert solution.countPalindromicSubsequences("abca") == 6
