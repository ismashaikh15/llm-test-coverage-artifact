import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/014_gameOfLife.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_014_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_live_cell_survives_with_two_neighbors():
    s = load_solution()
    board = [[1,1],[1,0]]
    s.gameOfLife(board)
    assert board == [[1,1],[1,1]]

def test_live_cell_dies_from_underpopulation():
    s = load_solution()
    board = [[1,0],[0,0]]
    s.gameOfLife(board)
    assert board == [[0,0],[0,0]]

def test_dead_cell_becomes_live_with_three_neighbors():
    s = load_solution()
    board = [[1,1],[1,0]]
    s.gameOfLife(board)
    assert board == [[1,1],[1,1]]

def test_standard_board_regression():
    s = load_solution()
    board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
    s.gameOfLife(board)
    assert board == [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
