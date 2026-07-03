import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/031_replaceWords.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_031_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_shortest_and_no_match_cases():
    s = load_solution()
    assert s.replaceWords(["cat","bat","rat"], "the cattle was rattled by the battery") == "the cat was rat by the bat"
    assert s.replaceWords(["a","aa","aaa"], "aaaa aaaaa") == "a a"
    assert s.replaceWords(["x"], "hello world") == "hello world"

def test_empty_dictionary_and_exact_root():
    s = load_solution()
    assert s.replaceWords([], "same sentence") == "same sentence"
    assert s.replaceWords(["dog"], "dogmatic dog") == "dog dog"
