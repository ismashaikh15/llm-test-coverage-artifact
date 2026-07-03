import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/007_setZeroes.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_007_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_middle_zero():
    s = load_solution()
    matrix = [[1,1,1],[1,0,1],[1,1,1]]
    s.setZeroes(matrix)
    assert matrix == [[1,0,1],[0,0,0],[1,0,1]]

def test_first_row_and_column_zeroes():
    s = load_solution()
    matrix = [[0,2,3],[4,5,6],[7,8,0]]
    s.setZeroes(matrix)
    assert matrix == [[0,0,0],[0,5,0],[0,0,0]]

def test_single_row_and_column_cases():
    s = load_solution()
    row = [[1,0,3]]
    s.setZeroes(row)
    assert row == [[0,0,0]]

    col = [[1],[0],[3]]
    s.setZeroes(col)
    assert col == [[0],[0],[0]]
