import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/022_pacificAtlantic.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_022_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(result):
    return sorted([list(x) for x in result])

def test_standard_case():
    s = load_solution()
    heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
    expected = [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
    assert normalize(s.pacificAtlantic(heights)) == expected

def test_single_cell():
    s = load_solution()
    assert normalize(s.pacificAtlantic([[1]])) == [[0,0]]

def test_two_by_two_same_height():
    s = load_solution()
    assert normalize(s.pacificAtlantic([[1,1],[1,1]])) == [[0,0],[0,1],[1,0],[1,1]]
