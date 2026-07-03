import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/033_findRedundantConnection.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_033_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_simple_triangle_cycle():
    s = load_solution()
    assert s.findRedundantConnection([[1,2],[1,3],[2,3]]) == [2,3]

def test_returns_last_edge_that_creates_cycle():
    s = load_solution()
    assert s.findRedundantConnection([[1,2],[2,3],[3,4],[1,4],[1,5]]) == [1,4]

def test_cycle_after_chain():
    s = load_solution()
    assert s.findRedundantConnection([[1,2],[2,3],[3,1]]) == [3,1]

def test_four_node_cycle():
    s = load_solution()
    assert s.findRedundantConnection([[1,2],[2,3],[3,4],[4,1]]) == [4,1]
