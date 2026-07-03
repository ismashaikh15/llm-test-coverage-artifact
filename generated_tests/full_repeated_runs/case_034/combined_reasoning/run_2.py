import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/034_findRedundantDirectedConnection.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_034_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_directed_redundant_cases():
    s = load_solution()
    assert s.findRedundantDirectedConnection([[1,2],[1,3],[2,3]]) == [2,3]
    assert s.findRedundantDirectedConnection([[1,2],[2,3],[3,4],[4,1],[1,5]]) == [4,1]

def test_two_parent_and_cycle_cases():
    s = load_solution()
    assert s.findRedundantDirectedConnection([[2,1],[3,1],[4,2],[1,4]]) == [2,1]
    assert s.findRedundantDirectedConnection([[1,2],[2,3],[1,3]]) == [1,3]
