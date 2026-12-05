from collections import Counter


def three_most_common(ids=list[int], nth_most_common: int = 3) -> list[int]:
    count = Counter(ids)
    most_common: list[tuple[int, int]] = count.most_common(nth_most_common)
    return [id for id, _ in most_common]


if __name__ == "__main__":
    user_input = input("Enter the array of IDs as a space seperated list: ")
    ids = [int(item.strip()) for item in user_input.split(" ")]
    most_common_ids = three_most_common(ids)
    print("The three most common IDs are:")
    print(most_common_ids)
