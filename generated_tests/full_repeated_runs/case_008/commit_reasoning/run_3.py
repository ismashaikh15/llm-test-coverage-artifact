import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/008_isInterleave.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_008_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_dp_true_path():
    s = load_solution()
    assert s.isInterleave("aabcc", "dbbca", "aadbbcbcac") is True

def test_dp_false_path():
    s = load_solution()
    assert s.isInterleave("aabcc", "dbbca", "aadbbbaccc") is False

def test_repeated_characters_true():
    s = load_solution()
    assert s.isInterleave("aa", "ab", "aaba") is True

def test_repeated_characters_false():
    s = load_solution()
    assert s.isInterleave("aa", "ab", "abaa") is True
