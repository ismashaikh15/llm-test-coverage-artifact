import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/031_replaceWords.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_031_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_replaces_with_matching_roots():
    s = load_solution()
    assert s.replaceWords(["cat", "bat", "rat"], "the cattle was rattled by the battery") == "the cat was rat by the bat"

def test_prefers_shortest_root():
    s = load_solution()
    assert s.replaceWords(["a", "aa", "aaa"], "aaaa aaaaa") == "a a"

def test_mixed_replaced_and_unchanged_words():
    s = load_solution()
    assert s.replaceWords(["blue", "green"], "bluebird red greenish") == "blue red green"

def test_empty_dictionary():
    s = load_solution()
    assert s.replaceWords([], "the sentence stays") == "the sentence stays"
