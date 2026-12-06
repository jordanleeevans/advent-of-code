from collections import Counter
from math import prod

from advent_of_code.utils import get_problem_input


def parse_ids(puzzle_input: str) -> list[int]:
    return [int(value) for value in puzzle_input.split()]


def three_most_common(ids: list[int], nth_most_common: int = 3) -> list[int]:
    count = Counter(ids)
    most_common: list[tuple[int, int]] = count.most_common(nth_most_common)
    return [item_id for item_id, _ in most_common]


def main() -> None:
    puzzle_input = get_problem_input(2026, 1)
    ids = parse_ids(puzzle_input)
    most_common_ids = three_most_common(ids)
    print(f"The three most common IDs are: {most_common_ids}")
    print(f"Their product is: {prod(most_common_ids)}")


if __name__ == "__main__":
    main()
