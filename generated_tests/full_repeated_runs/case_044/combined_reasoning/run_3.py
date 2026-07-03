import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/044_movesToChessboard.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_044_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.movesToChessboard([[0,1,1,0],[0,1,1,0],[1,0,0,1],[1,0,0,1]]) == 2

def test_already_chessboard():
    s = load_solution()
    assert s.movesToChessboard([[0,1],[1,0]]) == 0

def test_impossible_case():
    s = load_solution()
    assert s.movesToChessboard([[1,0],[1,0]]) == -1

def test_odd_size_valid_board():
    s = load_solution()
    assert s.movesToChessboard([[1,0,1],[0,1,0],[1,0,1]]) == 0
