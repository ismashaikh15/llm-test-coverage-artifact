import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/006_isNumber.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_006_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_valid_basic_decimal_and_integer():
    s = load_solution()
    assert s.isNumber("2") is True
    assert s.isNumber("0.1") is True
    assert s.isNumber(".9") is True

def test_valid_exponents():
    s = load_solution()
    assert s.isNumber("2e10") is True
    assert s.isNumber("-90E3") is True
    assert s.isNumber("6e-1") is True

def test_invalid_number_forms():
    s = load_solution()
    assert s.isNumber("abc") is False
    assert s.isNumber("1e") is False
    assert s.isNumber("1.2.3") is False
    assert s.isNumber("99e2.5") is False
