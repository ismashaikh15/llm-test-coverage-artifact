import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/002_isMatch.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_002_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_exact_match():
    s = load_solution()
    assert s.isMatch("aa", "aa") is True

def test_star_repetition():
    s = load_solution()
    assert s.isMatch("aa", "a*") is True

def test_no_match():
    s = load_solution()
    assert s.isMatch("aa", "a") is False
