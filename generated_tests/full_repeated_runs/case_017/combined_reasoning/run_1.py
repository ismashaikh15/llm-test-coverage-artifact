import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/017_isSelfCrossing.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_017_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_multiple_crossing_patterns():
    s = load_solution()
    assert s.isSelfCrossing([2, 1, 1, 2]) is True
    assert s.isSelfCrossing([1, 1, 2, 1, 1]) is True
    assert s.isSelfCrossing([1, 1, 1, 1]) is True

def test_non_crossing_patterns():
    s = load_solution()
    assert s.isSelfCrossing([1, 2, 3, 4]) is False
    assert s.isSelfCrossing([1, 1, 1]) is False
