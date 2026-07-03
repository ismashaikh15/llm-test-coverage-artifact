import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/030_isValid.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_030_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_valid_and_nested_cases():
    s = load_solution()
    assert s.isValid("<A></A>") is True
    assert s.isValid("<A><B></B><C></C></A>") is True

def test_invalid_tag_structure_cases():
    s = load_solution()
    assert s.isValid("<A></B>") is False
    assert s.isValid("<A>") is False
    assert s.isValid("<A></A><B></B>") is False

def test_invalid_tag_name_cases():
    s = load_solution()
    assert s.isValid("<a></a>") is False
    assert s.isValid("<ABCDEFGHIJ></ABCDEFGHIJ>") is False
