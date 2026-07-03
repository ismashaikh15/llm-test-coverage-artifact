import importlib.util
from pathlib import Path
import pytest


def load_solution_module():
    current = Path(__file__).resolve()
    possible_files = [
        current.parents[3] / "selected_data" / "testeval_behavior_50" / "solution_035.py",
        current.parents[3] / "selected_data" / "testeval_behavior_50" / "035.py",
        current.parents[3] / "selected_data" / "testeval_behavior_50" / "prompt_035.py",
        current.parents[3] / "selected_data" / "testeval_behavior_50" / "test_035.py",
    ]

    for path in possible_files:
        if path.exists():
            spec = importlib.util.spec_from_file_location("solution_035", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module

    for path in (current.parents[3] / "selected_data" / "testeval_behavior_50").glob("*.py"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        if "def knightProbability" in text:
            spec = importlib.util.spec_from_file_location("solution_035", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module

    raise FileNotFoundError("Could not find source file for case 035")


solution_module = load_solution_module()


def test_knight_zero_moves_stays_on_board():
    solution = solution_module.Solution()
    assert solution.knightProbability(3, 0, 0, 0) == pytest.approx(1.0)


def test_knight_one_move_from_corner():
    solution = solution_module.Solution()
    assert solution.knightProbability(3, 1, 0, 0) == pytest.approx(0.25)


def test_knight_one_move_from_center_on_small_board():
    solution = solution_module.Solution()
    assert solution.knightProbability(3, 1, 1, 1) == pytest.approx(0.0)


def test_knight_two_moves_example_case():
    solution = solution_module.Solution()
    assert solution.knightProbability(3, 2, 0, 0) == pytest.approx(0.0625)


def test_knight_larger_board_probability_range():
    solution = solution_module.Solution()
    result = solution.knightProbability(8, 3, 3, 3)
    assert 0.0 <= result <= 1.0