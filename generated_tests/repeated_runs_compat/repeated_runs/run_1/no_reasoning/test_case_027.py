import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/027_updateMatrix.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_027_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    mat = [[0,0,0],[0,1,0],[1,1,1]]
    assert s.updateMatrix(mat) == [[0,0,0],[0,1,0],[1,2,1]]

def test_all_zeroes():
    s = load_solution()
    assert s.updateMatrix([[0,0],[0,0]]) == [[0,0],[0,0]]

def test_single_one_next_to_zero():
    s = load_solution()
    assert s.updateMatrix([[0,1]]) == [[0,1]]
