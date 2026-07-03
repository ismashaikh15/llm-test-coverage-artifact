import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/026_findLongestWord.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_026_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.findLongestWord("abpcplea", ["ale","apple","monkey","plea"]) == "apple"

def test_tie_returns_lexicographically_smallest():
    s = load_solution()
    assert s.findLongestWord("abpcplea", ["a","b","c"]) == "a"

def test_no_match():
    s = load_solution()
    assert s.findLongestWord("abc", ["d","e"]) == ""
