import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/004_isMatch.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_004_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_star_consumes_multiple_chars():
    s = load_solution()
    assert s.isMatch("adceb", "*a*b") is True

def test_question_mark_requires_one_char():
    s = load_solution()
    assert s.isMatch("", "?") is False

def test_star_can_match_empty_suffix():
    s = load_solution()
    assert s.isMatch("abc", "abc*") is True

def test_branch_rejects_incompatible_suffix():
    s = load_solution()
    assert s.isMatch("acdcb", "a*c?b") is False
