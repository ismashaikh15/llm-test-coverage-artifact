import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/023_strongPasswordChecker.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_023_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_too_short_missing_requirements():
    s = load_solution()
    assert s.strongPasswordChecker("a") == 5

def test_length_six_but_missing_types():
    s = load_solution()
    assert s.strongPasswordChecker("aaaaaa") == 2

def test_repeated_characters_need_replacement():
    s = load_solution()
    assert s.strongPasswordChecker("aaa111") == 2

def test_already_strong():
    s = load_solution()
    assert s.strongPasswordChecker("Aa1abc") == 0
