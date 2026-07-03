import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/030_isValid.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_030_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_valid_code():
    s = load_solution()
    assert s.isValid("<A></A>") is True

def test_valid_nested_code():
    s = load_solution()
    assert s.isValid("<A><B></B></A>") is True

def test_invalid_mismatched_tag():
    s = load_solution()
    assert s.isValid("<A></B>") is False
