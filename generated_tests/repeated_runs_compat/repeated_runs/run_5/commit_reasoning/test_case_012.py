import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/012_getSkyline.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_012_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_height_change_events_regression():
    s = load_solution()
    buildings = [[2,9,10],[3,7,15],[5,12,12]]
    assert s.getSkyline(buildings) == [[2,10],[3,15],[7,12],[12,0]]

def test_removes_ended_buildings_regression():
    s = load_solution()
    assert s.getSkyline([[1,2,1],[2,3,2]]) == [[1,1],[2,2],[3,0]]

def test_same_right_edge_regression():
    s = load_solution()
    assert s.getSkyline([[1,5,3],[2,5,4]]) == [[1,3],[2,4],[5,0]]

def test_empty_input_regression():
    s = load_solution()
    assert s.getSkyline([]) == []
