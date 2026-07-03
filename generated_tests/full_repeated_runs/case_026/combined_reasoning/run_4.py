import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/026_findLongestWord.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_026_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_tie_and_no_match_cases():
    s = load_solution()
    assert s.findLongestWord("abpcplea", ["ale","apple","monkey","plea"]) == "apple"
    assert s.findLongestWord("abpcplea", ["b","a","c"]) == "a"
    assert s.findLongestWord("abc", ["acb"]) == ""

def test_empty_dictionary_and_exact_match():
    s = load_solution()
    assert s.findLongestWord("abc", []) == ""
    assert s.findLongestWord("abc", ["abc", "ab"]) == "abc"
