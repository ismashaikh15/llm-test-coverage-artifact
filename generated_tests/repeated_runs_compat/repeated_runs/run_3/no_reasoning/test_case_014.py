import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/014_gameOfLife.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_014_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_board():
    s = load_solution()
    board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
    s.gameOfLife(board)
    assert board == [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]

def test_single_dead_cell():
    s = load_solution()
    board = [[0]]
    s.gameOfLife(board)
    assert board == [[0]]

def test_single_live_cell_dies():
    s = load_solution()
    board = [[1]]
    s.gameOfLife(board)
    assert board == [[0]]
