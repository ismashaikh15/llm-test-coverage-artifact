import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/005_spiralOrder.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_005_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_shrinking_boundaries_square():
    s = load_solution()
    assert s.spiralOrder([[1,2,3],[4,5,6],[7,8,9]]) == [1,2,3,6,9,8,7,4,5]

def test_shrinking_boundaries_rectangle():
    s = load_solution()
    assert s.spiralOrder([[1,2,3],[4,5,6]]) == [1,2,3,6,5,4]

def test_one_column_boundary():
    s = load_solution()
    assert s.spiralOrder([[1],[2],[3],[4]]) == [1,2,3,4]


def test_one_row_boundary():
    s = load_solution()
    assert s.spiralOrder([[1,2,3,4]]) == [1,2,3,4]
