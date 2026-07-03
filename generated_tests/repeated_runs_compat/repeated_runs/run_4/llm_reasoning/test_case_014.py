import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/014_gameOfLife.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_014_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_transition():
    s = load_solution()
    board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
    s.gameOfLife(board)
    assert board == [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]

def test_underpopulation_death():
    s = load_solution()
    board = [[1,0],[0,0]]
    s.gameOfLife(board)
    assert board == [[0,0],[0,0]]

def test_block_still_life():
    s = load_solution()
    board = [[1,1],[1,1]]
    s.gameOfLife(board)
    assert board == [[1,1],[1,1]]

def test_reproduction():
    s = load_solution()
    board = [[1,1,1]]
    s.gameOfLife(board)
    assert board == [[0,1,0]]
