import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/033_findRedundantConnection.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_033_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_union_detects_triangle_cycle():
    s = load_solution()
    assert s.findRedundantConnection([[1,2],[1,3],[2,3]]) == [2,3]

def test_union_detects_late_cycle():
    s = load_solution()
    assert s.findRedundantConnection([[1,2],[2,3],[3,4],[1,4],[1,5]]) == [1,4]

def test_parent_compression_cycle_case():
    s = load_solution()
    assert s.findRedundantConnection([[1,4],[3,4],[1,3],[1,2],[4,5]]) == [1,3]

def test_simple_last_edge_cycle():
    s = load_solution()
    assert s.findRedundantConnection([[1,2],[2,3],[3,1]]) == [3,1]
