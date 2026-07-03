import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/023_strongPasswordChecker.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_023_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_short_password():
    s = load_solution()
    assert s.strongPasswordChecker("a") == 5

def test_missing_types():
    s = load_solution()
    assert s.strongPasswordChecker("aA1") == 3

def test_strong_password():
    s = load_solution()
    assert s.strongPasswordChecker("1337C0d3") == 0
