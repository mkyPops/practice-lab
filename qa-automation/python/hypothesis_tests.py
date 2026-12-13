"""
Property-based tests for a sorting function, a key/value parser, and a
data transformer, using the Hypothesis library.

Run with: pytest this_file.py
"""

from typing import Any, Dict, List
from hypothesis import given, strategies as st


# --- Implementations under test -------------------------------------------

def merge_sort(items: List[int]) -> List[int]:
    """Stable merge sort, returns a new sorted list."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left, right = merge_sort(items[:mid]), merge_sort(items[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def parse_kv(s: str) -> Dict[str, str]:
    """Parse 'k1=v1,k2=v2' style strings into a dict. Raises ValueError
    on malformed entries."""
    result: Dict[str, str] = {}
    if s == "":
        return result
    for pair in s.split(","):
        if "=" not in pair:
            raise ValueError(f"malformed pair: {pair!r}")
        key, value = pair.split("=", 1)
        if key == "":
            raise ValueError("empty key")
        result[key] = value
    return result


def format_kv(d: Dict[str, str]) -> str:
    """Inverse of parse_kv for dicts with simple, safe keys/values."""
    return ",".join(f"{k}={v}" for k, v in d.items())


def transform_records(records: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    """Normalize a list of records: lowercase keys, stringify + strip
    values, drop keys whose value is None."""
    out = []
    for record in records:
        normalized = {
            k.lower(): str(v).strip()
            for k, v in record.items()
            if v is not None
        }
        out.append(normalized)
    return out


# --- Hypothesis strategies --------------------------------------------------

simple_tokens = st.text(
    alphabet=st.characters(min_codepoint=97, max_codepoint=122),  # a-z only
    min_size=1,
    max_size=6,
)

kv_dicts = st.dictionaries(simple_tokens, simple_tokens, min_size=0, max_size=5)

record_values = st.one_of(st.none(), st.integers(), st.text(max_size=10))
records_strategy = st.lists(
    st.dictionaries(simple_tokens, record_values, min_size=0, max_size=4),
    max_size=10,
)


# --- Properties: sorting ----------------------------------------------------

@given(st.lists(st.integers()))
def test_sort_is_ordered(xs):
    result = merge_sort(xs)
    assert all(result[i] <= result[i + 1] for i in range(len(result) - 1))


@given(st.lists(st.
