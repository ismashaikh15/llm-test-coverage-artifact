import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/018_palindromePairs.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_018_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def normalize(result):
    return sorted(result)

def test_standard_multiple_pairs():
    s = load_solution()
    assert normalize(s.palindromePairs(["abcd","dcba","lls","s","sssll"])) == [[0,1],[1,0],[2,4],[3,2]]

def test_empty_string_with_palindrome_word():
    s = load_solution()
    assert normalize(s.palindromePairs(["a",""])) == [[0,1],[1,0]]

def test_two_word_reverse_pair():
    s = load_solution()
    assert normalize(s.palindromePairs(["bat","tab","cat"])) == [[0,1],[1,0]]

def test_no_valid_pair():
    s = load_solution()
    assert normalize(s.palindromePairs(["abc","def","ghi"])) == []
