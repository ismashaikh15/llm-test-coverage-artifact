import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/008_isInterleave.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_008_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_one_empty_first_string():
    s = load_solution()
    assert s.isInterleave("", "abc", "abc") is True

def test_one_empty_second_string():
    s = load_solution()
    assert s.isInterleave("abc", "", "abc") is True

def test_length_mismatch():
    s = load_solution()
    assert s.isInterleave("a", "b", "abc") is False

def test_alternating_characters():
    s = load_solution()
    assert s.isInterleave("abc", "def", "adbcef") is True
