import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    data_dir = current.parents[3] / "selected_data" / "testeval_behavior_50"

    for path in data_dir.glob("*.py"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        if "def" in text and "isSelfCrossing" in text:
            spec = importlib.util.spec_from_file_location("solution_016", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module

    raise FileNotFoundError("Could not find source file for case 016")


solution_module = load_solution_module()


def test_crossing_square_path():
    solution = solution_module.Solution()
    assert solution.isSelfCrossing([2, 1, 1, 2]) is True


def test_non_crossing_spiral_path():
    solution = solution_module.Solution()
    assert solution.isSelfCrossing([1, 2, 3, 4]) is False


def test_touching_overlap_case():
    solution = solution_module.Solution()
    assert solution.isSelfCrossing([1, 1, 1, 1]) is True


def test_complex_crossing_case():
    solution = solution_module.Solution()
    assert solution.isSelfCrossing([1, 1, 2, 1, 1]) is True


def test_short_path_cannot_cross():
    solution = solution_module.Solution()
    assert solution.isSelfCrossing([1, 1, 2]) is False
