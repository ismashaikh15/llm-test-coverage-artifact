import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/020_removeKdigits.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_020_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_stack_removal():
    s = load_solution()
    assert s.removeKdigits("1432219", 3) == "1219"

def test_remove_all_digits():
    s = load_solution()
    assert s.removeKdigits("10", 2) == "0"

def test_leading_zero_result():
    s = load_solution()
    assert s.removeKdigits("10200", 1) == "200"

def test_monotonic_increasing_number():
    s = load_solution()
    assert s.removeKdigits("123456", 3) == "123"
