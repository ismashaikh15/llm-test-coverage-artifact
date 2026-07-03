import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/021_trapRainWater.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_021_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_heap_boundary_regression_standard():
    s = load_solution()
    height_map = [[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]
    assert s.trapRainWater(height_map) == 4

def test_inner_cell_lower_than_boundary():
    s = load_solution()
    assert s.trapRainWater([[3,3,3],[3,1,3],[3,3,3]]) == 2

def test_no_water_when_boundary_low():
    s = load_solution()
    assert s.trapRainWater([[1,1,1],[1,2,1],[1,1,1]]) == 0

def test_small_grid_regression():
    s = load_solution()
    assert s.trapRainWater([[1,2,3]]) == 0
