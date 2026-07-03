import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/013_calculate.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_013_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_addition_and_multiplication():
    s = load_solution()
    assert s.calculate("3+2*2") == 7

def test_division_with_spaces():
    s = load_solution()
    assert s.calculate(" 3/2 ") == 1

def test_subtraction():
    s = load_solution()
    assert s.calculate("10-4") == 6
