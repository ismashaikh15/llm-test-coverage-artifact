import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/017_isSelfCrossing.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_017_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_basic_crossing():
    s = load_solution()
    assert s.isSelfCrossing([2, 1, 1, 2]) is True

def test_expanding_spiral_no_crossing():
    s = load_solution()
    assert s.isSelfCrossing([1, 2, 3, 4]) is False

def test_touching_crossing_case():
    s = load_solution()
    assert s.isSelfCrossing([1, 1, 2, 1, 1]) is True

def test_another_crossing_case():
    s = load_solution()
    assert s.isSelfCrossing([1, 1, 1, 1]) is True
