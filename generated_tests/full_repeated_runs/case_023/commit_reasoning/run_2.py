import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/023_strongPasswordChecker.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_023_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_short_password_insertions_regression():
    s = load_solution()
    assert s.strongPasswordChecker("a") == 5

def test_missing_character_classes_regression():
    s = load_solution()
    assert s.strongPasswordChecker("aaaaaa") == 2

def test_repetition_replacement_regression():
    s = load_solution()
    assert s.strongPasswordChecker("aaa111") == 2

def test_long_password_deletion_regression():
    s = load_solution()
    assert s.strongPasswordChecker("aaaaaaaaaaaaaaaaaaaaa") == 7
