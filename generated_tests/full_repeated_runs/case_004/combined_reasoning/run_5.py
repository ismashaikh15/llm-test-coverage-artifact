import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/004_isMatch.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_004_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_star_and_question_mark_core_cases():
    s = load_solution()
    assert s.isMatch("aa", "*") is True
    assert s.isMatch("ab", "a?") is True

def test_empty_and_boundary_cases():
    s = load_solution()
    assert s.isMatch("", "*") is True
    assert s.isMatch("", "?") is False

def test_complex_true_and_false_cases():
    s = load_solution()
    assert s.isMatch("adceb", "*a*b") is True
    assert s.isMatch("acdcb", "a*c?b") is False

def test_literal_with_trailing_star():
    s = load_solution()
    assert s.isMatch("abc", "abc*") is True
