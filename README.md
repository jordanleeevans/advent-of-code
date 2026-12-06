# Advent of Code

Solutions and notes for Advent of Code puzzles.

## Setup

Requires Python 3.12 or newer and [uv](https://docs.astral.sh/uv/).

```sh
uv sync
```

## Tests

```sh
uv run pytest
```

## Advent of Code session

Set your Advent of Code session cookie in `.env`:

```text
AOC_SESSION=your-session-cookie
```

Keep this file private; it is ignored by Git.

## Run a solution

```sh
uv run --env-file .env python -m advent_of_code.year2026.day01_dusty_shed
```
