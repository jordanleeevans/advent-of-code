from advent_of_code.year2026.day01_dusty_shed import parse_ids, three_most_common

EXAMPLE_INPUT = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_parse_ids():
    assert parse_ids(EXAMPLE_INPUT) == [
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ]


def test_three_most_common_example():
    assert three_most_common(parse_ids(EXAMPLE_INPUT)) == [57, 43, 76]


def test_three_most_common_with_duplicate_values():
    assert three_most_common([1, 2, 3, 1, 2, 1]) == [1, 2, 3]


def test_three_most_common_with_fewer_than_three_unique_values():
    assert three_most_common([5, 5, 5, 4, 4, 3, 2, 1]) == [5, 4, 3]
