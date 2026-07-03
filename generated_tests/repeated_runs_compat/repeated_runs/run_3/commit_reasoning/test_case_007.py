import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/007_setZeroes.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_007_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_zero_marks_row_and_column():
    s = load_solution()
    matrix = [[1,2,3],[4,0,6],[7,8,9]]
    s.setZeroes(matrix)
    assert matrix == [[1,0,3],[0,0,0],[7,0,9]]

def test_first_row_marker_regression():
    s = load_solution()
    matrix = [[1,0,3],[4,5,6],[7,8,9]]
    s.setZeroes(matrix)
    assert matrix == [[0,0,0],[4,0,6],[7,0,9]]

def test_first_column_marker_regression():
    s = load_solution()
    matrix = [[1,2,3],[0,5,6],[7,8,9]]
    s.setZeroes(matrix)
    assert matrix == [[0,2,3],[0,0,0],[0,8,9]]

def test_zero_in_bottom_right():
    s = load_solution()
    matrix = [[1,2],[3,0]]
    s.setZeroes(matrix)
    assert matrix == [[1,0],[0,0]]
