import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/030_isValid.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_030_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_valid_root_and_nested_tags():
    s = load_solution()
    assert s.isValid("<A><B></B></A>") is True

def test_rejects_mismatched_closing_tag():
    s = load_solution()
    assert s.isValid("<A></B>") is False

def test_rejects_invalid_tag_name_length():
    s = load_solution()
    assert s.isValid("<ABCDEFGHIJ></ABCDEFGHIJ>") is False

def test_rejects_text_outside_root():
    s = load_solution()
    assert s.isValid("<A></A><B></B>") is False
