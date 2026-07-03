import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/015_findMinHeightTrees.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_015_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_tree():
    s = load_solution()
    assert sorted(s.findMinHeightTrees(4, [[1,0],[1,2],[1,3]])) == [1]

def test_two_nodes():
    s = load_solution()
    assert sorted(s.findMinHeightTrees(2, [[0,1]])) == [0,1]

def test_single_node():
    s = load_solution()
    assert sorted(s.findMinHeightTrees(1, [])) == [0]
