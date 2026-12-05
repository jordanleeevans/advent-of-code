from .constants import EXAMPLE_ARRAY
from .main import three_most_common


def test_example():
    result = three_most_common(EXAMPLE_ARRAY)
    assert set(result) == {57, 76, 43}


def test_example_two():
    result = three_most_common([1, 2, 3, 1, 2, 1])
    assert set(result) == {1, 2, 3}


def test_example_three():
    result = three_most_common([5, 5, 5, 4, 4, 3, 2, 1])
    assert set(result) == {5, 4, 3}
