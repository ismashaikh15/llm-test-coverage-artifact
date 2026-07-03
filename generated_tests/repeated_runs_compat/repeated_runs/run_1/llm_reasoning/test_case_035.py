import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/035_knightProbability.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_035_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_probability():
    s = load_solution()
    assert abs(s.knightProbability(3, 2, 0, 0) - 0.0625) < 1e-9

def test_zero_moves_always_on_board():
    s = load_solution()
    assert abs(s.knightProbability(8, 0, 4, 4) - 1.0) < 1e-9

def test_corner_one_move_on_small_board():
    s = load_solution()
    assert abs(s.knightProbability(3, 1, 0, 0) - 0.25) < 1e-9

def test_one_by_one_with_move():
    s = load_solution()
    assert abs(s.knightProbability(1, 1, 0, 0) - 0.0) < 1e-9
