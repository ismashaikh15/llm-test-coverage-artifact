import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/031_replaceWords.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_031_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.replaceWords(["cat", "bat", "rat"], "the cattle was rattled by the battery") == "the cat was rat by the bat"

def test_no_replacement():
    s = load_solution()
    assert s.replaceWords(["a"], "hello world") == "hello world"

def test_shortest_root_used():
    s = load_solution()
    assert s.replaceWords(["a", "aa", "aaa"], "aaaa aaaaa") == "a a"
