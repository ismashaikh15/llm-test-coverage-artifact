import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/031_replaceWords.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_031_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_trie_prefix_replacement_regression():
    s = load_solution()
    assert s.replaceWords(["cat", "bat", "rat"], "the cattle was rattled by the battery") == "the cat was rat by the bat"

def test_shortest_prefix_regression():
    s = load_solution()
    assert s.replaceWords(["a","aa","aaa"], "aaaa") == "a"

def test_word_without_root_unchanged():
    s = load_solution()
    assert s.replaceWords(["pre"], "unknown prefix") == "unknown pre"

def test_empty_dictionary_regression():
    s = load_solution()
    assert s.replaceWords([], "nothing changes") == "nothing changes"
