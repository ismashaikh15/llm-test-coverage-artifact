import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/006_isNumber.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_006_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_simple_integer():
    s = load_solution()
    assert s.isNumber("2") is True

def test_simple_decimal():
    s = load_solution()
    assert s.isNumber("0.1") is True

def test_invalid_letters():
    s = load_solution()
    assert s.isNumber("abc") is False
