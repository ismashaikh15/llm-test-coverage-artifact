import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/002_isMatch.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_002_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_exact_and_dot_behaviour():
    s = load_solution()
    assert s.isMatch("ab", "a.") is True

def test_star_zero_and_multiple_behaviour():
    s = load_solution()
    assert s.isMatch("aab", "c*a*b") is True
    assert s.isMatch("aaa", "a*a") is True

def test_dot_star_behaviour():
    s = load_solution()
    assert s.isMatch("anything", ".*") is True

def test_regression_false_complex_pattern():
    s = load_solution()
    assert s.isMatch("mississippi", "mis*is*p*.") is False
