import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/010_solve.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_010_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_flips_surrounded_region():
    s = load_solution()
    board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
    s.solve(board)
    assert board == [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]

def test_preserves_border_connected_region():
    s = load_solution()
    board = [["O","O"],["O","O"]]
    s.solve(board)
    assert board == [["O","O"],["O","O"]]

def test_flips_fully_enclosed_region():
    s = load_solution()
    board = [["X","X","X"],["X","O","X"],["X","X","X"]]
    s.solve(board)
    assert board == [["X","X","X"],["X","X","X"],["X","X","X"]]

def test_empty_and_single_cell_cases():
    s = load_solution()
    empty = []
    s.solve(empty)
    assert empty == []

    one = [["O"]]
    s.solve(one)
    assert one == [["O"]]
