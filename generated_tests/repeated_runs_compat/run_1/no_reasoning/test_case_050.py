import importlib.util
from pathlib import Path

def load_solution():
    source = Path("selected_data/testeval_behavior_50/050_pushDominoes.py")
    spec = importlib.util.spec_from_file_location("source_050", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_example_with_balanced_forces():
    sol = load_solution()
    assert sol.pushDominoes(".L.R...LR..L..") == "LL.RR.LLRRLL.."

def test_all_standing_remain_standing():
    sol = load_solution()
    assert sol.pushDominoes("....") == "...."

def test_left_force_fills_left_side():
    sol = load_solution()
    assert sol.pushDominoes("...L") == "LLLL"

def test_right_force_fills_right_side():
    sol = load_solution()
    assert sol.pushDominoes("R...") == "RRRR"

def test_opposing_forces_leave_middle_when_odd_gap():
    sol = load_solution()
    assert sol.pushDominoes("R...L") == "RR.LL"

def test_opposing_forces_meet_even_gap():
    sol = load_solution()
    assert sol.pushDominoes("R..L") == "RRLL"
