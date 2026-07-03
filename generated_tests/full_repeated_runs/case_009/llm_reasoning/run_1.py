import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/009_findLadders.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_009_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(paths):
    return sorted(paths)

def test_multiple_shortest_paths():
    s = load_solution()
    result = s.findLadders("hit", "cog", ["hot","dot","dog","lot","log","cog"])
    expected = [["hit","hot","dot","dog","cog"], ["hit","hot","lot","log","cog"]]
    assert normalize(result) == normalize(expected)

def test_returns_empty_when_unreachable():
    s = load_solution()
    assert s.findLadders("hit", "cog", ["hot","dot","dog"]) == []

def test_single_letter_transformation():
    s = load_solution()
    assert s.findLadders("a", "c", ["a","b","c"]) == [["a","c"]]

def test_begin_to_end_with_one_middle_word():
    s = load_solution()
    assert s.findLadders("red", "tax", ["ted","tex","red","tax"]) == [["red","ted","tex","tax"]]
