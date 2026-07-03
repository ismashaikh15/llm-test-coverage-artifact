import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/019_isRectangleCover.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_019_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_valid_rectangle_cover():
    s = load_solution()
    rectangles = [[1,1,3,3],[3,1,4,2],[3,2,4,4],[1,3,2,4],[2,3,3,4]]
    assert s.isRectangleCover(rectangles) is True

def test_overlap_false():
    s = load_solution()
    rectangles = [[1,1,2,3],[1,3,2,4],[3,1,4,2],[3,2,4,4]]
    assert s.isRectangleCover(rectangles) is False

def test_gap_false():
    s = load_solution()
    rectangles = [[1,1,2,3],[1,3,2,4],[2,1,3,2],[3,1,4,2],[3,2,4,4]]
    assert s.isRectangleCover(rectangles) is False
