import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/024_originalDigits.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_024_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_simple_case():
    s = load_solution()
    assert s.originalDigits("owoztneoer") == "012"

def test_single_digit():
    s = load_solution()
    assert s.originalDigits("fviefuro") == "45"

def test_repeated_digits():
    s = load_solution()
    assert s.originalDigits("zerozero") == "00"
