"""
A composable data transformation pipeline.

Each stage is a pure function (input -> output). The `compose` helper
chains stages left-to-right into a single callable, and `Pipeline`
wraps that with a fluent `.pipe()` API for building pipelines
incrementally.
"""

from functools import reduce
from typing import Any, Callable, Iterable

Stage = Callable[[Any], Any]


def compose(*stages: Stage) -> Stage:
    """Combine stages into one function, applied left to right."""
    if not stages:
        return lambda x: x
    return reduce(lambda f, g: lambda x: g(f(x)), stages)


class Pipeline:
    """Immutable, fluent wrapper around a chain of pure stages."""

    def __init__(self, stages: Iterable[Stage] = ()):
        self._stages = tuple(stages)

    def pipe(self, stage: Stage) -> "Pipeline":
        # Returns a new Pipeline, keeping this one untouched (purity).
        return Pipeline(self._stages + (stage,))

    def run(self, data: Any) -> Any:
        return compose(*self._stages)(data)

    def __call__(self, data: Any) -> Any:
        return self.run(data)


# --- Example stages -------------------------------------------------

def strip_whitespace(records: list[dict]) -> list[dict]:
    return [{k: v.strip() if isinstance(v, str) else v for k, v in r.items()} for r in records]


def drop_empty_names(records: list[dict]) -> list[dict]:
    return [r for r in records if r.get("name")]


def add_full_name(records: list[dict]) -> list[dict]:
    return [{**r, "full_name": f"{r.get('first', '')} {r.get('last', '')}".strip()} for r in records]


if __name__ == "__main__":
    raw_data = [
        {"first": " Ada ", "last": "Lovelace ", "name": "ada"},
        {"first": "Alan", "last": "Turing", "name": ""},
    ]

    pipeline = (
        Pipeline()
        .pipe(strip_whitespace)
        .pipe(drop_empty_names)
        .pipe(add_full_name)
    )

    print(pipeline.run(raw_data))
