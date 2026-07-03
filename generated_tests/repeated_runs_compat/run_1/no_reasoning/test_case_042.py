import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/042_basicCalculatorIV.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_042_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_simple_expression():
    s = load_solution()
    assert s.basicCalculatorIV("e + 8 - a + 5", ["e"], [1]) == ["-1*a","14"]

def test_variable_multiplication():
    s = load_solution()
    assert s.basicCalculatorIV("a * b", [], []) == ["1*a*b"]

def test_numeric_expression():
    s = load_solution()
    assert s.basicCalculatorIV("1 + 2", [], []) == ["3"]
