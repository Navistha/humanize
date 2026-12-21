"""Property: src.humanize.number.fractional#non-numeric-passthrough

A string that is not a number, or None, comes back as its unchanged str output.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import fractional


def not_a_number(s):
    try:
        float(s)
    except ValueError:
        return True
    return False


strategies = {
    "value": st.none()
    | st.sampled_from(["", " ", "ten", "1/3", "1 3/10", "1,000", "-"])
    | st.text(alphabet="0123 /.,-+tex", max_size=20).filter(not_a_number)
    | st.text(max_size=50).filter(not_a_number),
}


def check(value):
    out = fractional(value)
    assert isinstance(out, str), (value, out)
    assert out == str(value), (value, out)


def _record_bins(value):
    if value is None:
        event("bin: none")
    if value == "":
        event("bin: empty-string")
    if value is not None and "/" in value:
        event("bin: fraction-like-text")
    if value is not None and value != value.strip():
        event("bin: surrounding-whitespace")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_fractional_non_numeric_passthrough(value):
    _record_bins(value)
    check(value)
