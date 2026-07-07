"""Smoke test: the package imports and advertises a version.

Kept deliberately trivial so CI is green from the first commit; real behavioural
tests arrive with each module.
"""

import twotower


def test_version_is_exposed() -> None:
    assert isinstance(twotower.__version__, str)
    assert twotower.__version__.count(".") == 2
