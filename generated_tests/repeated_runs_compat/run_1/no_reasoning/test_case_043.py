import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/043_canTransform.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_043_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_true_case():
    s = load_solution()
    assert s.canTransform("RXXLRXRXL", "XRLXXRRLX") is True

def test_wrong_order_false():
    s = load_solution()
    assert s.canTransform("XL", "RX") is False

def test_same_string_true():
    s = load_solution()
    assert s.canTransform("XL", "XL") is True
