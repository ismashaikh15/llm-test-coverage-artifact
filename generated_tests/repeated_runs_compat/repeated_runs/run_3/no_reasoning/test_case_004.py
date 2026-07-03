import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/004_isMatch.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_004_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_star_matches_all():
    s = load_solution()
    assert s.isMatch("aa", "*") is True

def test_question_mark_match():
    s = load_solution()
    assert s.isMatch("ab", "a?") is True

def test_literal_mismatch():
    s = load_solution()
    assert s.isMatch("cb", "?a") is False
