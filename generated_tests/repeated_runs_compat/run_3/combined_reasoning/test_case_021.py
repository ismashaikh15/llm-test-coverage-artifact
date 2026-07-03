import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/021_trapRainWater.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_021_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_and_center_bowl_cases():
    s = load_solution()
    assert s.trapRainWater([[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]) == 4
    assert s.trapRainWater([[3,3,3],[3,1,3],[3,3,3]]) == 2

def test_multiple_inner_cells_and_no_water():
    s = load_solution()
    assert s.trapRainWater([[5,5,5,5],[5,1,1,5],[5,5,5,5]]) == 8
    assert s.trapRainWater([[1,1,1],[1,2,1],[1,1,1]]) == 0

def test_small_grid_boundary():
    s = load_solution()
    assert s.trapRainWater([[1,2,3]]) == 0
