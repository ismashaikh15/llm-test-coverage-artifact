import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "038_removeComments.py"

    spec = importlib.util.spec_from_file_location("solution_038", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_line_comment_removed():
    solution = solution_module.Solution()
    source = ["int a = 1; // comment", "int b = 2;"]
    assert solution.removeComments(source) == ["int a = 1; ", "int b = 2;"]


def test_block_comment_single_line_removed():
    solution = solution_module.Solution()
    source = ["a/*comment*/b"]
    assert solution.removeComments(source) == ["ab"]


def test_block_comment_across_multiple_lines():
    solution = solution_module.Solution()
    source = ["a/*comment", "still comment", "end*/b"]
    assert solution.removeComments(source) == ["ab"]


def test_line_comment_inside_block_comment_is_ignored():
    solution = solution_module.Solution()
    source = ["a/* // still block comment */b"]
    assert solution.removeComments(source) == ["ab"]


def test_example_style_case():
    solution = solution_module.Solution()
    source = [
        "/*Test program */",
        "int main()",
        "{ ",
        "  // variable declaration ",
        "int a, b, c;",
        "/* This is a test",
        "   multiline  ",
        "   comment for ",
        "   testing */",
        "a = b + c;",
        "}"
    ]
    assert solution.removeComments(source) == [
        "int main()",
        "{ ",
        "int a, b, c;",
        "a = b + c;",
        "}"
    ]
