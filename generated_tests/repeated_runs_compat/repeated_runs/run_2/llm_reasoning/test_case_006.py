import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/006_isNumber.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_006_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_signed_integer():
    s = load_solution()
    assert s.isNumber("+3") is True
    assert s.isNumber("-3") is True

def test_decimal_variants():
    s = load_solution()
    assert s.isNumber("4.") is True
    assert s.isNumber(".9") is True

def test_exponent_valid():
    s = load_solution()
    assert s.isNumber("2e10") is True

def test_invalid_exponent():
    s = load_solution()
    assert s.isNumber("1e") is False
