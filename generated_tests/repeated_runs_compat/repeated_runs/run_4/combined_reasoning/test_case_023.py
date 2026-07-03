import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/023_strongPasswordChecker.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_023_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_short_missing_and_strong_cases():
    s = load_solution()
    assert s.strongPasswordChecker("a") == 5
    assert s.strongPasswordChecker("1337C0d3") == 0


def test_repetition_and_missing_types():
    s = load_solution()
    assert s.strongPasswordChecker("aaaaaa") == 2
    assert s.strongPasswordChecker("aaa111") == 2

def test_long_repeated_password():
    s = load_solution()
    assert s.strongPasswordChecker("aaaaaaaaaaaaaaaaaaaaa") == 7
