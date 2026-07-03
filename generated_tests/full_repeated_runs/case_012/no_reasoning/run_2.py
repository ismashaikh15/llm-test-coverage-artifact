import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/012_getSkyline.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_012_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_skyline():
    s = load_solution()
    buildings = [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]]
    assert s.getSkyline(buildings) == [[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]]

def test_empty_buildings():
    s = load_solution()
    assert s.getSkyline([]) == []

def test_single_building():
    s = load_solution()
    assert s.getSkyline([[1,3,4]]) == [[1,4],[3,0]]
