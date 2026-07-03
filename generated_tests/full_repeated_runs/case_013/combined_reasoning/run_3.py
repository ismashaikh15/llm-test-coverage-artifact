import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/013_calculate.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_013_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_precedence_and_spaces():
    s = load_solution()
    assert s.calculate("3+2*2") == 7
    assert s.calculate(" 3+5 / 2 ") == 5

def test_division_truncation():
    s = load_solution()
    assert s.calculate("3/2") == 1

def test_subtract_and_multiply():
    s = load_solution()
    assert s.calculate("14-3*2") == 8

def test_all_operators():
    s = load_solution()
    assert s.calculate("100/10+6*2-3") == 19
