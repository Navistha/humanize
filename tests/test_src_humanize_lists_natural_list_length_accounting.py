"""Property: src.humanize.lists.natural_list#length-accounting.

For any text items, the output length is the total item length plus one ' and '
when there are at least two items and one ', ' for each item beyond two, so
nothing is lost, trimmed or added.
"""

from hypothesis import given
from hypothesis import strategies as st

from humanize.lists import natural_list

strategies = {
    "items": st.lists(st.text(alphabet="ab, \n{}%\u00e9", max_size=8), max_size=20),
}


def check(items):
    out = natural_list(items)
    n = len(items)
    separators = len(" and ") * (n >= 2) + len(", ") * max(0, n - 2)
    expected = sum(len(s) for s in items) + separators
    assert isinstance(out, str), (items, out)
    assert len(out) == expected, (items, out, len(out), expected)


@given(**strategies)
def test_natural_list_length_accounting(items):
    check(items)
