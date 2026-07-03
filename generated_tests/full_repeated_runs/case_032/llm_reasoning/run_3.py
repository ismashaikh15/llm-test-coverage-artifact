import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/032_findNumberOfLIS.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_032_llm_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_multiple_lis_standard():
    s = load_solution()
    assert s.findNumberOfLIS([1,3,5,4,7]) == 2

def test_all_elements_equal():
    s = load_solution()
    assert s.findNumberOfLIS([2,2,2,2,2]) == 5

def test_strictly_increasing_one_lis():
    s = load_solution()
    assert s.findNumberOfLIS([1,2,3,4]) == 1

def test_strictly_decreasing_each_single_lis():
    s = load_solution()
    assert s.findNumberOfLIS([4,3,2,1]) == 4
