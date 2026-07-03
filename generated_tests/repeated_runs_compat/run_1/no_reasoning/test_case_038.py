import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/038_removeComments.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_038_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_line_comment_removed():
    s = load_solution()
    source = ["int a = 0; // initialize"]
    assert s.removeComments(source) == ["int a = 0; "]

def test_block_comment_removed():
    s = load_solution()
    source = ["a/*comment*/b"]
    assert s.removeComments(source) == ["ab"]

def test_no_comment():
    s = load_solution()
    source = ["int main()"]
    assert s.removeComments(source) == ["int main()"]
