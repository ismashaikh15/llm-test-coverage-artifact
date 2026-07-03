import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/011_minCut.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_011_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.minCut("aab") == 1

def test_single_character():
    s = load_solution()
    assert s.minCut("a") == 0

def test_already_palindrome():
    s = load_solution()
    assert s.minCut("aba") == 0
