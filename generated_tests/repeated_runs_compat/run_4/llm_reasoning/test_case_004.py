import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/004_isMatch.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_004_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_empty_string_star():
    s = load_solution()
    assert s.isMatch("", "*") is True

def test_mixed_true_case():
    s = load_solution()
    assert s.isMatch("adceb", "*a*b") is True

def test_mixed_false_case():
    s = load_solution()
    assert s.isMatch("acdcb", "a*c?b") is False

def test_exact_literal_match():
    s = load_solution()
    assert s.isMatch("abc", "abc") is True
