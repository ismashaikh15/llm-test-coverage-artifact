import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/038_removeComments.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_038_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_line_and_inline_block_comments():
    s = load_solution()
    assert s.removeComments(["a//comment"]) == ["a"]
    assert s.removeComments(["ab/*cd*/ef"]) == ["abef"]

def test_multiline_block_and_normal_code():
    s = load_solution()
    assert s.removeComments(["a/*start", "middle", "end*/b"]) == ["ab"]
    assert s.removeComments(["int a;", "int b;"]) == ["int a;", "int b;"]

def test_mixed_comment_types():
    s = load_solution()
    source = ["int a; // line", "/* block */", "int b;"]
    assert s.removeComments(source) == ["int a; ", "int b;"]
