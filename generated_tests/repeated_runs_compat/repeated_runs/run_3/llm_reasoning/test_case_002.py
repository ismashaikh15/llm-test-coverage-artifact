import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/002_isMatch.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_002_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_dot_matches_single_character():
    s = load_solution()
    assert s.isMatch("ab", "a.") is True

def test_dot_star_matches_anything():
    s = load_solution()
    assert s.isMatch("ab", ".*") is True

def test_zero_occurrences_from_star():
    s = load_solution()
    assert s.isMatch("aab", "c*a*b") is True

def test_complex_false_case():
    s = load_solution()
    assert s.isMatch("mississippi", "mis*is*p*.") is False
