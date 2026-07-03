import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/027_updateMatrix.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_027_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_and_corner_cases():
    s = load_solution()
    assert s.updateMatrix([[0,0,0],[0,1,0],[1,1,1]]) == [[0,0,0],[0,1,0],[1,2,1]]
    assert s.updateMatrix([[0,1,1],[1,1,1],[1,1,1]]) == [[0,1,2],[1,2,3],[2,3,4]]

def test_multiple_zero_and_line_cases():
    s = load_solution()
    assert s.updateMatrix([[0,1],[1,0]]) == [[0,1],[1,0]]
    assert s.updateMatrix([[1,1,0,1]]) == [[2,1,0,1]]
