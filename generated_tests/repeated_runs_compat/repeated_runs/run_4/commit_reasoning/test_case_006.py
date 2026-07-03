import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/006_isNumber.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_006_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_invalid_multiple_dots():
    s = load_solution()
    assert s.isNumber("1.2.3") is False

def test_invalid_sign_position():
    s = load_solution()
    assert s.isNumber("95a54e53") is False

def test_valid_exponent_with_sign():
    s = load_solution()
    assert s.isNumber("-90E3") is True
    assert s.isNumber("6e-1") is True

def test_invalid_exponent_decimal_after_e():
    s = load_solution()
    assert s.isNumber("99e2.5") is False
