import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/026_findLongestWord.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_026_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_longest_subsequence_selected():
    s = load_solution()
    assert s.findLongestWord("abpcplea", ["ale","apple","monkey","plea"]) == "apple"

def test_lexicographic_tiebreak():
    s = load_solution()
    assert s.findLongestWord("abpcplea", ["b","a","c"]) == "a"

def test_empty_dictionary():
    s = load_solution()
    assert s.findLongestWord("abc", []) == ""

def test_word_equal_to_source():
    s = load_solution()
    assert s.findLongestWord("abc", ["abc", "ab"]) == "abc"
