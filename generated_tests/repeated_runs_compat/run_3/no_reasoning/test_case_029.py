import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/029_findUnsortedSubarray.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_029_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.findUnsortedSubarray([2,6,4,8,10,9,15]) == 5

def test_already_sorted():
    s = load_solution()
    assert s.findUnsortedSubarray([1,2,3,4]) == 0

def test_reverse_sorted():
    s = load_solution()
    assert s.findUnsortedSubarray([4,3,2,1]) == 4
