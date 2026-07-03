import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/020_removeKdigits.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_020_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_stack_pops_larger_previous_digits():
    s = load_solution()
    assert s.removeKdigits("1432219", 3) == "1219"

def test_removes_trailing_digits_when_increasing():
    s = load_solution()
    assert s.removeKdigits("123456", 3) == "123"

def test_strips_leading_zeroes_regression():
    s = load_solution()
    assert s.removeKdigits("10200", 1) == "200"

def test_all_digits_removed_returns_zero():
    s = load_solution()
    assert s.removeKdigits("10", 2) == "0"
