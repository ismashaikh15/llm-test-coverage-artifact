import importlib.util
from pathlib import Path

SOURCE_FILE = Path("selected_data/testeval_behavior_50/040_asteroidCollision.py")

def load_solution():
    spec = importlib.util.spec_from_file_location("solution_040_combined_reasoning", SOURCE_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Solution()

def test_collision_outcomes():
    s = load_solution()
    assert s.asteroidCollision([5,10,-5]) == [5,10]
    assert s.asteroidCollision([8,-8]) == []
    assert s.asteroidCollision([10,2,-5]) == [10]

def test_no_collision_orders():
    s = load_solution()
    assert s.asteroidCollision([1,2,3]) == [1,2,3]
    assert s.asteroidCollision([-2,-1,1,2]) == [-2,-1,1,2]
