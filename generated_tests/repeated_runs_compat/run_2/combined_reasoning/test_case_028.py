import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/028_findCircleNum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_028_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_multiple_component_cases():
    s = load_solution()
    assert s.findCircleNum([[1,1,0],[1,1,0],[0,0,1]]) == 2
    assert s.findCircleNum([[1,0,0],[0,1,0],[0,0,1]]) == 3

def test_transitive_and_single_cases():
    s = load_solution()
    assert s.findCircleNum([[1,1,0],[1,1,1],[0,1,1]]) == 1
    assert s.findCircleNum([[1]]) == 1
