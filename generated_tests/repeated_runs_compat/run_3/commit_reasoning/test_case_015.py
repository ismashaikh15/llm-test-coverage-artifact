import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/015_findMinHeightTrees.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_015_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_leaf_trimming_reaches_single_center():
    s = load_solution()
    assert sorted(s.findMinHeightTrees(4, [[1,0],[1,2],[1,3]])) == [1]

def test_leaf_trimming_reaches_two_centers():
    s = load_solution()
    edges = [[0,1],[1,2],[2,3]]
    assert sorted(s.findMinHeightTrees(4, edges)) == [1,2]

def test_star_tree_center_regression():
    s = load_solution()
    edges = [[0,1],[0,2],[0,3],[0,4]]
    assert sorted(s.findMinHeightTrees(5, edges)) == [0]

def test_single_node_regression():
    s = load_solution()
    assert sorted(s.findMinHeightTrees(1, [])) == [0]
