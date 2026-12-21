"""Property: src.humanize.lists.natural_list#split-round-trip.

For items without spaces or commas, splitting the output at its last ' and '
and then at each ', ' gives back exactly the original items in order.
"""

from hypothesis import given
from hypothesis import strategies as st

from humanize.lists import natural_list

strategies = {
    "items": st.lists(
        st.sampled_from(["", "and", "a", "b"])
        | st.text(alphabet="andxyz\n", max_size=6),
        min_size=1,
        max_size=20,
    ),
}


def check(items):
    out = natural_list(items)
    if " and " in out:
        head, last = out.rsplit(" and ", 1)
        parsed = head.split(", ") + [last]
    else:
        parsed = [out]
    assert parsed == items, (items, out, parsed)


@given(**strategies)
def test_natural_list_split_round_trip(items):
    check(items)
