import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/043_canTransform.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_043_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_transform_true():
    s = load_solution()
    assert s.canTransform("RXXLRXRXL", "XRLXXRRLX") is True

def test_l_moves_left():
    s = load_solution()
    assert s.canTransform("XL", "LX") is True

def test_r_moves_right():
    s = load_solution()
    assert s.canTransform("RX", "XR") is True

def test_invalid_sequence():
    s = load_solution()
    assert s.canTransform("XL", "RX") is False
