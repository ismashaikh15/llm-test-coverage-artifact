import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "037_minStickers.py"

    spec = importlib.util.spec_from_file_location("solution_037", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_example_case_requires_three_stickers():
    solution = solution_module.Solution()
    stickers = ["with", "example", "science"]
    assert solution.minStickers(stickers, "thehat") == 3


def test_impossible_case_returns_negative_one():
    solution = solution_module.Solution()
    stickers = ["notice", "possible"]
    assert solution.minStickers(stickers, "basicbasic") == -1


def test_single_sticker_can_form_target():
    solution = solution_module.Solution()
    stickers = ["abc"]
    assert solution.minStickers(stickers, "abc") == 1


def test_repeated_characters_need_multiple_stickers():
    solution = solution_module.Solution()
    stickers = ["a", "b", "ab"]
    assert solution.minStickers(stickers, "aabb") == 2


def test_empty_target_needs_zero_stickers():
    solution = solution_module.Solution()
    stickers = ["anything", "else"]
    assert solution.minStickers(stickers, "") == 0
