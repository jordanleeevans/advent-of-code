import re

import pytest
import requests

from advent_of_code.utils import get_problem_input

AOC_INPUT_PATTERN = re.compile(r"^https://adventofcode\.com/\d+/day/\d+/input$")


def test_get_problem_input_success(requests_mock, monkeypatch):
    monkeypatch.setenv("AOC_SESSION", "test-session")
    requests_mock.get(AOC_INPUT_PATTERN, text="12345\n", status_code=200)

    result = get_problem_input(2024, 5)

    assert result == "12345\n"
    assert requests_mock.last_request.url == "https://adventofcode.com/2024/day/5/input"
    assert requests_mock.last_request.headers["Cookie"] == "session=test-session"


@pytest.mark.parametrize("status_code", [400, 404, 500])
def test_get_problem_input_http_error(requests_mock, monkeypatch, status_code):
    monkeypatch.setenv("AOC_SESSION", "test-session")
    requests_mock.get(AOC_INPUT_PATTERN, status_code=status_code)

    with pytest.raises(requests.HTTPError, match=str(status_code)):
        get_problem_input(2024, 25)


def test_get_problem_input_requires_session(monkeypatch):
    monkeypatch.delenv("AOC_SESSION", raising=False)

    with pytest.raises(RuntimeError, match="AOC_SESSION"):
        get_problem_input(2024, 5)
