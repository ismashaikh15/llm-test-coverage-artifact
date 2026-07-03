import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/037_minStickers.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_037_baseline_prompting", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_standard_case():
    s = load_solution()
    assert s.minStickers(["with","example","science"], "thehat") == 3

def test_impossible_case():
    s = load_solution()
    assert s.minStickers(["notice","possible"], "basicbasic") == -1

def test_single_sticker_exact():
    s = load_solution()
    assert s.minStickers(["abc"], "abc") == 1
