import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/013_calculate.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_013_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_operator_precedence():
    s = load_solution()
    assert s.calculate("3+2*2") == 7

def test_integer_division_truncates():
    s = load_solution()
    assert s.calculate("3/2") == 1


def test_spaces_and_mixed_operators():
    s = load_solution()
    assert s.calculate(" 3+5 / 2 ") == 5


def test_multiplication_then_subtraction():
    s = load_solution()
    assert s.calculate("14-3*2") == 8
