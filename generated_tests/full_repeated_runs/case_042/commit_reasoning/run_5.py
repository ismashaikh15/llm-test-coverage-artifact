import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "042_basicCalculatorIV.py"

    spec = importlib.util.spec_from_file_location("solution_042", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_simple_number_expression():
    solution = solution_module.Solution()
    assert solution.basicCalculatorIV("1 + 2", [], []) == ["3"]


def test_variable_substitution_to_number():
    solution = solution_module.Solution()
    assert solution.basicCalculatorIV("e + 8 - a + 5", ["e"], [1]) == ["-1*a", "14"]


def test_multiplication_of_variables():
    solution = solution_module.Solution()
    assert solution.basicCalculatorIV("a * b * c + b * a * c * 4", [], []) == ["5*a*b*c"]


def test_parentheses_and_subtraction():
    solution = solution_module.Solution()
    assert solution.basicCalculatorIV("(a - b) * (b - c) + (c - a)", [], []) == [
        "1*a*b",
        "-1*a*c",
        "-1*b*b",
        "1*b*c",
        "-1*a",
        "1*c",
    ]


def test_all_variables_evaluated():
    solution = solution_module.Solution()
    assert solution.basicCalculatorIV("a * b + c", ["a", "b", "c"], [2, 3, 4]) == ["10"]


def test_partial_variable_evaluation():
    solution = solution_module.Solution()
    assert solution.basicCalculatorIV("a * b + b * b", ["a"], [3]) == ["1*b*b", "3*b"]


def test_zero_terms_removed():
    solution = solution_module.Solution()
    assert solution.basicCalculatorIV("a - a", [], []) == []
