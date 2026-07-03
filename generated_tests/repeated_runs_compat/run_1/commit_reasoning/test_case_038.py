import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/038_removeComments.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_038_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_line_comment_regression():
    s = load_solution()
    assert s.removeComments(["abc//comment"]) == ["abc"]

def test_block_comment_same_line_regression():
    s = load_solution()
    assert s.removeComments(["a/*x*/b"]) == ["ab"]

def test_block_comment_across_lines_regression():
    s = load_solution()
    assert s.removeComments(["a/*x", "y", "z*/b"]) == ["ab"]

def test_keeps_regular_code_lines():
    s = load_solution()
    assert s.removeComments(["int a;", "int b;"]) == ["int a;", "int b;"]
