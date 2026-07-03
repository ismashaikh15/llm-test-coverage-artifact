import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/021_trapRainWater.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_021_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_basin():
    s = load_solution()
    height_map = [[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]
    assert s.trapRainWater(height_map) == 4

def test_center_bowl():
    s = load_solution()
    assert s.trapRainWater([[3,3,3],[3,1,3],[3,3,3]]) == 2

def test_two_inner_low_cells():
    s = load_solution()
    assert s.trapRainWater([[5,5,5,5],[5,1,1,5],[5,5,5,5]]) == 8

def test_too_small_grid():
    s = load_solution()
    assert s.trapRainWater([[1,2],[3,4]]) == 0
