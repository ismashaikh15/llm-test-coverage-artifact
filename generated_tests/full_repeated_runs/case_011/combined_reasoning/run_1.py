import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/011_minCut.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_011_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_and_palindrome_cases():
    s = load_solution()
    assert s.minCut("aab") == 1
    assert s.minCut("racecar") == 0

def test_boundary_small_strings():
    s = load_solution()
    assert s.minCut("a") == 0
    assert s.minCut("ab") == 1

def test_multiple_cut_case():
    s = load_solution()
    assert s.minCut("abc") == 2

def test_repeated_characters_no_cut():
    s = load_solution()
    assert s.minCut("aaaa") == 0
