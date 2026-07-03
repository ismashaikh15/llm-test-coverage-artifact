import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/042_basicCalculatorIV.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_042_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_substitution():
    s = load_solution()
    assert s.basicCalculatorIV("e + 8 - a + 5", ["e"], [1]) == ["-1*a","14"]

def test_polynomial_multiplication():
    s = load_solution()
    assert s.basicCalculatorIV("a * b", [], []) == ["1*a*b"]

def test_parentheses():
    s = load_solution()
    assert s.basicCalculatorIV("(e + 8) * (e - 8)", ["e"], [1]) == ["-63"]

def test_like_terms():
    s = load_solution()
    assert s.basicCalculatorIV("a + a", [], []) == ["2*a"]
