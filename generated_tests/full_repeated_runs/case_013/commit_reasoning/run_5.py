import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/013_calculate.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_013_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_multiplication_before_addition_regression():
    s = load_solution()
    assert s.calculate("3+2*2") == 7

def test_division_before_addition_regression():
    s = load_solution()
    assert s.calculate("3+5/2") == 5

def test_subtraction_with_multiplication_regression():
    s = load_solution()
    assert s.calculate("10-2*3") == 4

def test_large_number_and_spaces():
    s = load_solution()
    assert s.calculate(" 100 / 10 + 6 * 2 ") == 22
