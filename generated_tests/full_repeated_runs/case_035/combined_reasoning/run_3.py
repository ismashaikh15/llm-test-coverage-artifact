import importlib.util
from pathlib import Path
import pytest


def load_solution_module():
    current = Path(__file__).resolve()
    data_dir = current.parents[3] / "selected_data" / "testeval_behavior_50"

    possible_files = [
        data_dir / "solution_035.py",
        data_dir / "035.py",
        data_dir / "prompt_035.py",
        data_dir / "test_035.py",
    ]

    for path in possible_files:
        if path.exists():
            spec = importlib.util.spec_from_file_location("solution_035", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module

    for path in data_dir.glob("*.py"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        if "def knightProbability" in text:
            spec = importlib.util.spec_from_file_location("solution_035", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module

    raise FileNotFoundError("Could not find source file for case 035")


solution_module = load_solution_module()


def test_no_moves_always_one():
    solution = solution_module.Solution()
    assert solution.knightProbability(5, 0, 2, 2) == pytest.approx(1.0)


def test_corner_has_two_valid_moves_on_three_board():
    solution = solution_module.Solution()
    assert solution.knightProbability(3, 1, 0, 0) == pytest.approx(0.25)


def test_center_has_no_valid_moves_on_three_board():
    solution = solution_module.Solution()
    assert solution.knightProbability(3, 1, 1, 1) == pytest.approx(0.0)


def test_two_moves_from_corner_matches_known_value():
    solution = solution_module.Solution()
    assert solution.knightProbability(3, 2, 0, 0) == pytest.approx(0.0625)


def test_larger_case_probability_range():
    solution = solution_module.Solution()
    result = solution.knightProbability(8, 5, 3, 3)
    assert 0.0 <= result <= 1.0
