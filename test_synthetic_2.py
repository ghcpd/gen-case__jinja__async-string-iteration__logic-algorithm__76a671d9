"""Synthetic regression test for async string iteration behavior.

When iterating over a string inside a for-loop in async mode, each character
of the string should be yielded individually — matching the sync behavior.
"""
import pytest
from jinja2 import Environment


@pytest.fixture
def async_env():
    return Environment(enable_async=True)


def test_async_string_iteration(async_env):
    """Nested for-loops over strings must iterate character-by-character
    in async mode, exactly as they do in sync mode.

    Regression: async rendering started treating bare strings passed to
    inner for-loops as single-element iterables rather than iterating
    their characters.
    """
    tmpl = async_env.from_string(
        "{% for row in table %}"
        "{% set rowloop = loop %}"
        "{% for cell in row %}"
        "[{{ rowloop.index }}|{{ loop.index }}]"
        "{% endfor %}"
        "{% endfor %}"
    )
    result = tmpl.render(table=["ab", "cd"])
    assert result == "[1|1][1|2][2|1][2|2]"
