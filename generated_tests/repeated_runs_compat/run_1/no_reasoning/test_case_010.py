import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/010_solve.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_010_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_board():
    s = load_solution()
    board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
    s.solve(board)
    assert board == [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]

def test_all_x_board():
    s = load_solution()
    board = [["X","X"],["X","X"]]
    s.solve(board)
    assert board == [["X","X"],["X","X"]]

def test_border_o_preserved():
    s = load_solution()
    board = [["O"]]
    s.solve(board)
    assert board == [["O"]]
