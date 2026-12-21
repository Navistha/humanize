"""Property: src.humanize.lists.natural_list#any-iterable-same-result.

A one-shot generator, a tuple and a dict's keys view give the same output as a
list holding the same items in the same order.
"""

from hypothesis import given
from hypothesis import strategies as st

from humanize.lists import natural_list

strategies = {
    "items": st.lists(st.text(alphabet="abcd, ", max_size=6), unique=True, max_size=20),
}


def check(items):
    from_list = natural_list(list(items))
    from_generator = natural_list(s for s in items)
    from_tuple = natural_list(tuple(items))
    from_keys = natural_list(dict.fromkeys(items).keys())
    assert from_generator == from_list, (items, from_generator, from_list)
    assert from_tuple == from_list, (items, from_tuple, from_list)
    assert from_keys == from_list, (items, from_keys, from_list)


@given(**strategies)
def test_natural_list_any_iterable_same_result(items):
    check(items)
