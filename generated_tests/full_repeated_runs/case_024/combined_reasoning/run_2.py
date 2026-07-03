import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/024_originalDigits.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_024_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_and_repeated_cases():
    s = load_solution()
    assert s.originalDigits("owoztneoer") == "012"
    assert s.originalDigits("zerozero") == "00"

def test_all_digits_once():
    s = load_solution()
    text = "zeroonetwothreefourfivesixseveneightnine"
    assert s.originalDigits(text) == "0123456789"

def test_unordered_digits():
    s = load_solution()
    assert s.originalDigits("nineninezero") == "099"
