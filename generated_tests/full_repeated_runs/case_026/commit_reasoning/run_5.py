import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/026_findLongestWord.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_026_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_subsequence_matching_regression():
    s = load_solution()
    assert s.findLongestWord("abpcplea", ["ale","apple","monkey","plea"]) == "apple"

def test_lexicographic_sort_regression():
    s = load_solution()
    assert s.findLongestWord("abpcplea", ["b","a","c"]) == "a"

def test_rejects_non_subsequence_regression():
    s = load_solution()
    assert s.findLongestWord("abc", ["acb"]) == ""

def test_prefers_longer_word_over_shorter():
    s = load_solution()
    assert s.findLongestWord("bab", ["ba","ab","bab"]) == "bab"
