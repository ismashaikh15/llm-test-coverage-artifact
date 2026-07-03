import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/007_setZeroes.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_007_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_zero_in_middle():
    s = load_solution()
    matrix = [[1,1,1],[1,0,1],[1,1,1]]
    s.setZeroes(matrix)
    assert matrix == [[1,0,1],[0,0,0],[1,0,1]]

def test_no_zeroes():
    s = load_solution()
    matrix = [[1,2],[3,4]]
    s.setZeroes(matrix)
    assert matrix == [[1,2],[3,4]]

def test_single_zero():
    s = load_solution()
    matrix = [[0]]
    s.setZeroes(matrix)
    assert matrix == [[0]]
