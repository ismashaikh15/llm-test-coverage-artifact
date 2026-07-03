import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/011_minCut.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_011_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_updates_cut_when_palindrome_prefix_exists():
    s = load_solution()
    assert s.minCut("aab") == 1

def test_entire_string_palindrome_regression():
    s = load_solution()
    assert s.minCut("abccba") == 0

def test_multiple_cut_regression():
    s = load_solution()
    assert s.minCut("aabc") == 2


def test_two_character_non_palindrome_boundary():
    s = load_solution()
    assert s.minCut("ab") == 1
