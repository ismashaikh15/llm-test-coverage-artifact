import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/030_isValid.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_030_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_valid_nested_tags():
    s = load_solution()
    assert s.isValid("<A><B></B><C></C></A>") is True

def test_invalid_lowercase_tag_name():
    s = load_solution()
    assert s.isValid("<a></a>") is False

def test_invalid_unclosed_tag():
    s = load_solution()
    assert s.isValid("<A>") is False

def test_invalid_text_outside_root():
    s = load_solution()
    assert s.isValid("text<A></A>") is False
