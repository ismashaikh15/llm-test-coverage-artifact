import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/042_basicCalculatorIV.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_042_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_substitution_parentheses_and_like_terms():
    s = load_solution()
    assert s.basicCalculatorIV("e + 8 - a + 5", ["e"], [1]) == ["-1*a","14"]
    assert s.basicCalculatorIV("(e + 8) * (e - 8)", ["e"], [1]) == ["-63"]
    assert s.basicCalculatorIV("a + a", [], []) == ["2*a"]

def test_polynomial_multiplication_and_numeric():
    s = load_solution()
    assert s.basicCalculatorIV("a * b", [], []) == ["1*a*b"]
    assert s.basicCalculatorIV("1 + 2", [], []) == ["3"]
