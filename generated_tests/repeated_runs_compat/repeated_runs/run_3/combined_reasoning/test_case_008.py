import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/008_isInterleave.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_008_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_true_and_false_cases():
    s = load_solution()
    assert s.isInterleave("aabcc", "dbbca", "aadbbcbcac") is True
    assert s.isInterleave("aabcc", "dbbca", "aadbbbaccc") is False

def test_empty_string_boundaries():
    s = load_solution()
    assert s.isInterleave("", "", "") is True
    assert s.isInterleave("", "abc", "abc") is True
    assert s.isInterleave("abc", "", "abc") is True

def test_length_mismatch_and_repeated_chars():
    s = load_solution()
    assert s.isInterleave("a", "b", "abc") is False
    assert s.isInterleave("aa", "ab", "aaba") is True
