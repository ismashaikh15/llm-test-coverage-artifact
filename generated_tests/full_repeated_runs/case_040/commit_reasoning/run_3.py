import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "040_asteroidCollision.py"

    spec = importlib.util.spec_from_file_location("solution_040", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_no_collision_all_positive():
    solution = solution_module.Solution()
    assert solution.asteroidCollision([1, 2, 3]) == [1, 2, 3]


def test_no_collision_all_negative():
    solution = solution_module.Solution()
    assert solution.asteroidCollision([-3, -2, -1]) == [-3, -2, -1]


def test_smaller_negative_explodes():
    solution = solution_module.Solution()
    assert solution.asteroidCollision([5, 10, -5]) == [5, 10]


def test_equal_size_both_explode():
    solution = solution_module.Solution()
    assert solution.asteroidCollision([8, -8]) == []


def test_larger_negative_destroys_positive():
    solution = solution_module.Solution()
    assert solution.asteroidCollision([10, 2, -5]) == [10]


def test_negative_survives_after_destroying_multiple():
    solution = solution_module.Solution()
    assert solution.asteroidCollision([1, 2, 3, -10]) == [-10]


def test_mixed_direction_no_collision():
    solution = solution_module.Solution()
    assert solution.asteroidCollision([-2, -1, 1, 2]) == [-2, -1, 1, 2]
