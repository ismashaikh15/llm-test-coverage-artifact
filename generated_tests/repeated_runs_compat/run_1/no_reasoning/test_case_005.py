import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/005_spiralOrder.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_005_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_square_matrix():
    s = load_solution()
    assert s.spiralOrder([[1,2,3],[4,5,6],[7,8,9]]) == [1,2,3,6,9,8,7,4,5]

def test_single_row():
    s = load_solution()
    assert s.spiralOrder([[1,2,3]]) == [1,2,3]

def test_single_column():
    s = load_solution()
    assert s.spiralOrder([[1],[2],[3]]) == [1,2,3]
