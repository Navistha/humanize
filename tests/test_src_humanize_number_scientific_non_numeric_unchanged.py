"""Property: src.humanize.number.scientific#non-numeric-unchanged

Input that cannot be read as a number, including None and the empty string,
comes back as its plain string form whatever the precision.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import scientific


def not_a_number(text):
    try:
        float(text)
    except ValueError:
        return True
    return False


strategies = {
    "value": st.none()
    | st.sampled_from(["", " ", "foo", "1,000", "12abc", "1e", "--1"])
    | st.text(alphabet="abefinx019 .,-+_\n", max_size=20).filter(not_a_number)
    | st.text(max_size=20).filter(not_a_number),
    "precision": st.integers(0, 20),
}


def check(value, precision):
    out = scientific(value, precision)
    assert isinstance(out, str), (value, precision, out)
    assert out == str(value), (value, precision, out)


def _record_bins(value):
    if value is None:
        event("bin: none")
    if value == "":
        event("bin: empty")
    if value is not None and len(value) > 0 and value.strip() == "":
        event("bin: whitespace-only")
    if value is not None and value[:1] in tuple("0123456789"):
        event("bin: starts-with-digit")
    if value is not None and value.strip() != "" and value != value.strip():
        event("bin: surrounding-whitespace")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_scientific_non_numeric_unchanged(value, precision):
    _record_bins(value)
    check(value, precision)
