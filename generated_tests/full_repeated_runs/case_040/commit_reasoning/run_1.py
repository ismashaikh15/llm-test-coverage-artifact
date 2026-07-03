import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/040_asteroidCollision.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_040_commit_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_stack_collision_positive_survives():
    s = load_solution()
    assert s.asteroidCollision([5,10,-5]) == [5,10]

def test_stack_collision_equal_destroyed():
    s = load_solution()
    assert s.asteroidCollision([8,-8]) == []

def test_chain_collision_regression():
    s = load_solution()
    assert s.asteroidCollision([10,2,-5]) == [10]

def test_no_collision_opposite_order():
    s = load_solution()
    assert s.asteroidCollision([-2,-1,1,2]) == [-2,-1,1,2]
