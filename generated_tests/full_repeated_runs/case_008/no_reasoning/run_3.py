import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/008_isInterleave.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_008_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_true_case():
    s = load_solution()
    assert s.isInterleave("aabcc", "dbbca", "aadbbcbcac") is True

def test_standard_false_case():
    s = load_solution()
    assert s.isInterleave("aabcc", "dbbca", "aadbbbaccc") is False

def test_empty_strings():
    s = load_solution()
    assert s.isInterleave("", "", "") is True
