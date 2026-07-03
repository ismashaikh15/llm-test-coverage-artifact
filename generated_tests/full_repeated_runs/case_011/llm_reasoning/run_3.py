import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/011_minCut.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_011_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_needs_one_cut():
    s = load_solution()
    assert s.minCut("aab") == 1

def test_no_cut_for_full_palindrome():
    s = load_solution()
    assert s.minCut("racecar") == 0

def test_all_different_characters():
    s = load_solution()
    assert s.minCut("abc") == 2

def test_repeated_characters():
    s = load_solution()
    assert s.minCut("aaaa") == 0
