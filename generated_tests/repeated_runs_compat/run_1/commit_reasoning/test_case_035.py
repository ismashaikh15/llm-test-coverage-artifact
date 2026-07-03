import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/035_knightProbability.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_035_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_dp_transition_standard():
    s = load_solution()
    assert abs(s.knightProbability(3, 2, 0, 0) - 0.0625) < 1e-9

def test_base_case_zero_moves():
    s = load_solution()
    assert abs(s.knightProbability(5, 0, 2, 2) - 1.0) < 1e-9

def test_all_moves_leave_one_by_one_board():
    s = load_solution()
    assert abs(s.knightProbability(1, 1, 0, 0) - 0.0) < 1e-9

def test_corner_one_move_regression():
    s = load_solution()
    assert abs(s.knightProbability(3, 1, 0, 0) - 0.25) < 1e-9
