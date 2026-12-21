"""Property test: src.humanize.number._format_not_finite#label-parses-back.

For every non-finite value the returned label, parsed with float(), gives back
the same kind of value: NaN for NaN, and the infinity of the same sign for an
infinity.
"""

import math

from hypothesis import example, given, settings
from hypothesis import strategies as st

from humanize.number import _format_not_finite

strategies = {
    "value": st.sampled_from(
        [
            float("nan"),
            float("-nan"),
            float("inf"),
            float("-inf"),
            1e308 * 10,
            -1e308 * 10,
            float("inf") - float("inf"),
        ]
    )
}


def check(value):
    out = _format_not_finite(value)
    try:
        parsed = float(out)
    except ValueError:
        raise AssertionError(
            f"label {out!r} for value={value!r} does not parse as a float"
        )
    if math.isnan(value):
        assert math.isnan(parsed), (value, out, parsed)
    else:
        assert parsed == value, (value, out, parsed)


@settings(max_examples=2000, deadline=None)
@given(**strategies)
@example(value=float("nan"))  # bin: nan
@example(value=float("inf"))  # bin: positive-infinity
@example(value=float("-inf"))  # bin: negative-infinity
def test_format_not_finite_label_parses_back(value):
    check(value)
