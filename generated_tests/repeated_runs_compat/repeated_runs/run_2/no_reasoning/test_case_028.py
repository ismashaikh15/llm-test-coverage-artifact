import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/028_findCircleNum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_028_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_two_provinces():
    s = load_solution()
    assert s.findCircleNum([[1,1,0],[1,1,0],[0,0,1]]) == 2

def test_one_province():
    s = load_solution()
    assert s.findCircleNum([[1,1,1],[1,1,1],[1,1,1]]) == 1

def test_three_provinces():
    s = load_solution()
    assert s.findCircleNum([[1,0,0],[0,1,0],[0,0,1]]) == 3
