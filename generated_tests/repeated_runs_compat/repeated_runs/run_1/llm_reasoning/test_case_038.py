import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/038_removeComments.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_038_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_line_comment():
    s = load_solution()
    assert s.removeComments(["a//comment"]) == ["a"]

def test_inline_block_comment():
    s = load_solution()
    assert s.removeComments(["ab/*cd*/ef"]) == ["abef"]

def test_multiline_block_comment():
    s = load_solution()
    source = ["a/*start", "middle", "end*/b"]
    assert s.removeComments(source) == ["ab"]

def test_mixed_comments():
    s = load_solution()
    source = ["int a; // line", "/* block */", "int b;"]
    assert s.removeComments(source) == ["int a; ", "int b;"]
