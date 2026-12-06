import os

import requests


def get_problem_input(year: int, day: int) -> str:
    session_cookie = os.getenv("AOC_SESSION")
    if not session_cookie:
        raise RuntimeError(
            "Set the AOC_SESSION environment variable to fetch puzzle input."
        )

    url = f"https://adventofcode.com/{year}/day/{day}/input"
    response = requests.get(
        url,
        cookies={"session": session_cookie},
        timeout=30,
    )
    response.raise_for_status()
    return response.text
