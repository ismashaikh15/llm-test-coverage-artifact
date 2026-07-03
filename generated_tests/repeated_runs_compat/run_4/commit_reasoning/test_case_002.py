import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/002_isMatch.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_002_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_star_zero_occurrence_regression():
    s = load_solution()
    assert s.isMatch("aab", "c*a*b") is True

def test_star_multiple_occurrence_regression():
    s = load_solution()
    assert s.isMatch("aaa", "a*a") is True

def test_dot_star_regression():
    s = load_solution()
    assert s.isMatch("abc", ".*") is True

def test_rejects_partial_match_regression():
    s = load_solution()
    assert s.isMatch("mississippi", "mis*is*p*.") is False
