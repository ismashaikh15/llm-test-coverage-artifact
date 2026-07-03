import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/014_gameOfLife.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_014_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_transition():
    s = load_solution()
    board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
    s.gameOfLife(board)
    assert board == [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]

def test_still_life_and_single_cell():
    s = load_solution()
    block = [[1,1],[1,1]]
    s.gameOfLife(block)
    assert block == [[1,1],[1,1]]

    single = [[1]]
    s.gameOfLife(single)
    assert single == [[0]]

def test_reproduction_and_underpopulation():
    s = load_solution()
    reproduction = [[1,1],[1,0]]
    s.gameOfLife(reproduction)
    assert reproduction == [[1,1],[1,1]]

    under = [[1,0],[0,0]]
    s.gameOfLife(under)
    assert under == [[0,0],[0,0]]
