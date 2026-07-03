import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/015_findMinHeightTrees.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_015_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_single_center():
    s = load_solution()
    assert sorted(s.findMinHeightTrees(4, [[1,0],[1,2],[1,3]])) == [1]

def test_two_centers():
    s = load_solution()
    edges = [[3,0],[3,1],[3,2],[3,4],[5,4]]
    assert sorted(s.findMinHeightTrees(6, edges)) == [3,4]

def test_line_tree_odd_nodes():
    s = load_solution()
    assert sorted(s.findMinHeightTrees(5, [[0,1],[1,2],[2,3],[3,4]])) == [2]

def test_line_tree_even_nodes():
    s = load_solution()
    assert sorted(s.findMinHeightTrees(4, [[0,1],[1,2],[2,3]])) == [1,2]
