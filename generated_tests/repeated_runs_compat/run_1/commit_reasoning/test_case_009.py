import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/009_findLadders.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_009_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(paths):
    return sorted(paths)

def test_bfs_shortest_only_regression():
    s = load_solution()
    result = s.findLadders("hit", "cog", ["hot","dot","dog","lot","log","cog"])
    expected = [["hit","hot","dot","dog","cog"], ["hit","hot","lot","log","cog"]]
    assert normalize(result) == normalize(expected)

def test_does_not_return_longer_paths():
    s = load_solution()
    result = s.findLadders("a", "c", ["a","b","c"])
    assert result == [["a","c"]]

def test_end_word_missing_regression():
    s = load_solution()
    assert s.findLadders("hit", "cog", ["hot","dot","dog","lot","log"]) == []

def test_no_possible_neighbor_chain():
    s = load_solution()
    assert s.findLadders("abc", "xyz", ["abd","xbc","xyc","xyz"]) == [["abc", "xbc", "xyc", "xyz"]]
