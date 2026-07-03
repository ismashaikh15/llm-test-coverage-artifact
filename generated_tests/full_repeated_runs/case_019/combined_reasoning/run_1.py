import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/019_isRectangleCover.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_019_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_valid_and_single_rectangle_cases():
    s = load_solution()
    rectangles = [[1,1,3,3],[3,1,4,2],[3,2,4,4],[1,3,2,4],[2,3,3,4]]
    assert s.isRectangleCover(rectangles) is True
    assert s.isRectangleCover([[0,0,1,1]]) is True

def test_gap_and_overlap_cases():
    s = load_solution()
    gap = [[1,1,2,3],[1,3,2,4],[2,1,3,2],[3,1,4,2],[3,2,4,4]]
    overlap = [[1,1,3,3],[2,2,4,4]]
    assert s.isRectangleCover(gap) is False
    assert s.isRectangleCover(overlap) is False

def test_duplicate_rectangle_false():
    s = load_solution()
    assert s.isRectangleCover([[0,0,1,1],[0,0,1,1]]) is False
