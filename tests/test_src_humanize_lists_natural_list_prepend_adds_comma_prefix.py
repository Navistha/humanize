"""Property: src.humanize.lists.natural_list#prepend-adds-comma-prefix.

Putting a new item in front of a list of at least two items only adds that
item and ', ' to the front of the output.
"""

from hypothesis import given
from hypothesis import strategies as st

from humanize.lists import natural_list

_text = st.text(alphabet="ab, \n", max_size=8)
strategies = {
    "first": _text,
    "items": st.lists(_text, min_size=2, max_size=20),
}


def check(first, items):
    shorter = natural_list(items)
    longer = natural_list([first] + items)
    assert longer == first + ", " + shorter, (first, items, shorter, longer)


@given(**strategies)
def test_natural_list_prepend_adds_comma_prefix(first, items):
    check(first, items)
