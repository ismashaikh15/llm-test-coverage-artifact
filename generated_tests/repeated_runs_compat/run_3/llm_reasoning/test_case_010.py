import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/010_solve.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_010_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_surrounded_region_flipped():
    s = load_solution()
    board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
    s.solve(board)
    assert board == [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]

def test_border_connected_region_preserved():
    s = load_solution()
    board = [["O","O"],["O","O"]]
    s.solve(board)
    assert board == [["O","O"],["O","O"]]

def test_mixed_border_and_surrounded():
    s = load_solution()
    board = [["X","O","X"],["O","O","X"],["X","X","O"]]
    s.solve(board)
    assert board == [["X","O","X"],["O","O","X"],["X","X","O"]]

def test_empty_board():
    s = load_solution()
    board = []
    s.solve(board)
    assert board == []
