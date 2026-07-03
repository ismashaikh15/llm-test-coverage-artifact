import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "050_pushDominoes.py"

    spec = importlib.util.spec_from_file_location("solution_050", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_example_case():
    solution = solution_module.Solution()
    assert solution.pushDominoes(".L.R...LR..L..") == "LL.RR.LLRRLL.."


def test_all_standing_dominoes_remain_standing():
    solution = solution_module.Solution()
    assert solution.pushDominoes("....") == "...."


def test_left_force_fills_to_left():
    solution = solution_module.Solution()
    assert solution.pushDominoes("...L") == "LLLL"


def test_right_force_fills_to_right():
    solution = solution_module.Solution()
    assert solution.pushDominoes("R...") == "RRRR"


def test_balanced_opposing_forces_leave_middle_standing():
    solution = solution_module.Solution()
    assert solution.pushDominoes("R.L") == "R.L"


def test_opposing_forces_even_gap():
    solution = solution_module.Solution()
    assert solution.pushDominoes("R..L") == "RRLL"


def test_opposing_forces_odd_gap():
    solution = solution_module.Solution()
    assert solution.pushDominoes("R...L") == "RR.LL"


def test_separated_left_and_right_forces():
    solution = solution_module.Solution()
    assert solution.pushDominoes("L.....R") == "L.....R"
