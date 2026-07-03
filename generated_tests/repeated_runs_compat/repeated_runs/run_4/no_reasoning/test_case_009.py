import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/009_findLadders.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_009_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(paths):
    return sorted(paths)

def test_standard_word_ladder():
    s = load_solution()
    result = s.findLadders("hit", "cog", ["hot","dot","dog","lot","log","cog"])
    expected = [["hit","hot","dot","dog","cog"], ["hit","hot","lot","log","cog"]]
    assert normalize(result) == normalize(expected)

def test_no_end_word():
    s = load_solution()
    assert s.findLadders("hit", "cog", ["hot","dot","dog","lot","log"]) == []

def test_direct_change():
    s = load_solution()
    assert s.findLadders("a", "c", ["a","b","c"]) == [["a","c"]]
