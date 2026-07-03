import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/034_findRedundantDirectedConnection.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_034_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_two_parent_regression():
    s = load_solution()
    assert s.findRedundantDirectedConnection([[1,2],[1,3],[2,3]]) == [2,3]

def test_cycle_regression():
    s = load_solution()
    assert s.findRedundantDirectedConnection([[1,2],[2,3],[3,4],[4,1],[1,5]]) == [4,1]

def test_two_parent_cycle_regression():
    s = load_solution()
    assert s.findRedundantDirectedConnection([[2,1],[3,1],[4,2],[1,4]]) == [2,1]

def test_another_two_parent_case():
    s = load_solution()
    assert s.findRedundantDirectedConnection([[4,2],[1,5],[5,2],[5,3],[2,4]]) == [4,2]
