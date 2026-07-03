import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/005_spiralOrder.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_005_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_rectangle_matrix():
    s = load_solution()
    assert s.spiralOrder([[1,2,3,4],[5,6,7,8],[9,10,11,12]]) == [1,2,3,4,8,12,11,10,9,5,6,7]

def test_single_element():
    s = load_solution()
    assert s.spiralOrder([[7]]) == [7]

def test_two_by_two_matrix():
    s = load_solution()
    assert s.spiralOrder([[1,2],[3,4]]) == [1,2,4,3]

def test_tall_rectangle():
    s = load_solution()
    assert s.spiralOrder([[1,2],[3,4],[5,6]]) == [1,2,4,6,5,3]
