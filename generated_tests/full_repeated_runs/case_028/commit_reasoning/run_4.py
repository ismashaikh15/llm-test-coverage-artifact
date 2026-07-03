import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/028_findCircleNum.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_028_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_union_connected_component_regression():
    s = load_solution()
    assert s.findCircleNum([[1,1,0],[1,1,0],[0,0,1]]) == 2

def test_transitive_connection_regression():
    s = load_solution()
    assert s.findCircleNum([[1,1,0],[1,1,1],[0,1,1]]) == 1

def test_no_union_edges_regression():
    s = load_solution()
    assert s.findCircleNum([[1,0,0],[0,1,0],[0,0,1]]) == 3

def test_single_node_regression():
    s = load_solution()
    assert s.findCircleNum([[1]]) == 1
