import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "019_isRectangleCover.py"

    spec = importlib.util.spec_from_file_location("solution_019", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_perfect_rectangle_cover_true():
    solution = solution_module.Solution()
    rectangles = [
        [1, 1, 3, 3],
        [3, 1, 4, 2],
        [3, 2, 4, 4],
        [1, 3, 2, 4],
        [2, 3, 3, 4],
    ]
    assert solution.isRectangleCover(rectangles) is True


def test_gap_in_rectangle_returns_false():
    solution = solution_module.Solution()
    rectangles = [
        [1, 1, 2, 3],
        [1, 3, 2, 4],
        [3, 1, 4, 2],
        [3, 2, 4, 4],
    ]
    assert solution.isRectangleCover(rectangles) is False


def test_overlap_returns_false():
    solution = solution_module.Solution()
    rectangles = [
        [1, 1, 3, 3],
        [3, 1, 4, 2],
        [1, 3, 2, 4],
        [2, 2, 4, 4],
    ]
    assert solution.isRectangleCover(rectangles) is False


def test_single_rectangle_is_perfect_cover():
    solution = solution_module.Solution()
    rectangles = [[0, 0, 2, 2]]
    assert solution.isRectangleCover(rectangles) is True


def test_two_adjacent_rectangles_cover_larger_rectangle():
    solution = solution_module.Solution()
    rectangles = [[0, 0, 1, 1], [1, 0, 2, 1]]
    assert solution.isRectangleCover(rectangles) is True


def test_duplicate_rectangle_causes_overlap_false():
    solution = solution_module.Solution()
    rectangles = [[0, 0, 1, 1], [0, 0, 1, 1]]
    assert solution.isRectangleCover(rectangles) is False
