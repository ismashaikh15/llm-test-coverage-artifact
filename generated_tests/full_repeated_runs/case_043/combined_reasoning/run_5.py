import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "043_canTransform.py"

    spec = importlib.util.spec_from_file_location("solution_043", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_example_true_case():
    solution = solution_module.Solution()
    assert solution.canTransform("RXXLRXRXL", "XRLXXRRLX") is True


def test_different_non_x_order_returns_false():
    solution = solution_module.Solution()
    assert solution.canTransform("X", "L") is False
    assert solution.canTransform("XL", "LX") is True


def test_l_cannot_move_right():
    solution = solution_module.Solution()
    assert solution.canTransform("LX", "XL") is False


def test_r_cannot_move_left():
    solution = solution_module.Solution()
    assert solution.canTransform("XR", "RX") is False


def test_r_can_move_right():
    solution = solution_module.Solution()
    assert solution.canTransform("RX", "XR") is True


def test_same_string_returns_true():
    solution = solution_module.Solution()
    assert solution.canTransform("XLXR", "XLXR") is True


def test_invalid_order_of_l_and_r_returns_false():
    solution = solution_module.Solution()
    assert solution.canTransform("XLXR", "XRXL") is False
