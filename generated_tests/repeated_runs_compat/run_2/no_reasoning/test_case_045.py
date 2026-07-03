import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/045_kthSmallestPrimeFraction.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_045_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.kthSmallestPrimeFraction([1,2,3,5], 3) == [2,5]

def test_first_fraction():
    s = load_solution()
    assert s.kthSmallestPrimeFraction([1,7], 1) == [1,7]

def test_another_case():
    s = load_solution()
    assert s.kthSmallestPrimeFraction([1,2,3,5], 1) == [1,5]
