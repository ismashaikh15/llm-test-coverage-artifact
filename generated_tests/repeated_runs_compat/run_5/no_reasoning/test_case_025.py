import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/025_circularArrayLoop.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_025_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_true_case():
    s = load_solution()
    assert s.circularArrayLoop([2,-1,1,2,2]) is True

def test_standard_false_case():
    s = load_solution()
    assert s.circularArrayLoop([-1,2]) is False

def test_single_element_false():
    s = load_solution()
    assert s.circularArrayLoop([1]) is False
