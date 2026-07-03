import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/037_minStickers.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_037_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_minimum_stickers():
    s = load_solution()
    assert s.minStickers(["with","example","science"], "thehat") == 3

def test_impossible_target():
    s = load_solution()
    assert s.minStickers(["notice","possible"], "basicbasic") == -1

def test_reuse_same_sticker():
    s = load_solution()
    assert s.minStickers(["a","b","ab"], "abab") == 2

def test_empty_target():
    s = load_solution()
    assert s.minStickers(["abc"], "") == 0
