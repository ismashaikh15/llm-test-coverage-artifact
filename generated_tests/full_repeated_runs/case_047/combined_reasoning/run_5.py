import importlib.util
from pathlib import Path

def load_solution():
    source = Path("selected_data/testeval_behavior_50/047_validTicTacToe.py")
    spec = importlib.util.spec_from_file_location("source_047", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_empty_board_is_valid():
    sol = load_solution()
    assert sol.validTicTacToe(["   ", "   ", "   "]) is True

def test_o_cannot_move_first():
    sol = load_solution()
    assert sol.validTicTacToe(["O  ", "   ", "   "]) is False

def test_x_wins_with_valid_count():
    sol = load_solution()
    assert sol.validTicTacToe(["XXX", "OO ", "   "]) is True

def test_o_wins_with_equal_count():
    sol = load_solution()
    assert sol.validTicTacToe(["OOO", "XX ", "X  "]) is True

def test_both_players_cannot_win():
    sol = load_solution()
    assert sol.validTicTacToe(["XXX", "OOO", "   "]) is False

def test_too_many_x_moves_invalid():
    sol = load_solution()
    assert sol.validTicTacToe(["XXX", "XOO", "   "]) is False
