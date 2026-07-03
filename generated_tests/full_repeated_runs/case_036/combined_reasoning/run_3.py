import importlib.util
from pathlib import Path


def load_solution_module():
    current = Path(__file__).resolve()
    source_path = current.parents[3] / "selected_data" / "testeval_behavior_50" / "036_maxSumOfThreeSubarrays.py"

    spec = importlib.util.spec_from_file_location("solution_036", source_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


solution_module = load_solution_module()


def test_example_case():
    solution = solution_module.Solution()
    nums = [1, 2, 1, 2, 6, 7, 5, 1]
    assert solution.maxSumOfThreeSubarrays(nums, 2) == [0, 3, 5]


def test_k_one_with_equal_values_returns_lexicographically_smallest():
    solution = solution_module.Solution()
    nums = [1, 1, 1, 1, 1, 1]
    assert solution.maxSumOfThreeSubarrays(nums, 1) == [0, 1, 2]


def test_k_one_with_large_values_at_edges():
    solution = solution_module.Solution()
    nums = [4, 3, 2, 1, 2, 3, 4]
    assert solution.maxSumOfThreeSubarrays(nums, 1) == [0, 1, 6]


def test_repeating_window_sums_choose_earliest_valid_indices():
    solution = solution_module.Solution()
    nums = [1, 2, 1, 2, 1, 2, 1, 2, 1]
    assert solution.maxSumOfThreeSubarrays(nums, 2) == [0, 2, 4]


def test_three_non_overlapping_subarrays_cover_whole_array():
    solution = solution_module.Solution()
    nums = [5, 1, 4, 2, 3, 6]
    assert solution.maxSumOfThreeSubarrays(nums, 2) == [0, 2, 4]
