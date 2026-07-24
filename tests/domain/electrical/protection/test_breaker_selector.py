import pytest

from openep.domain.electrical.protection.breaker_selector import (
    BreakerSelector,
)


def test_select_b10():
    breaker = BreakerSelector.select(8)

    assert breaker.designation == "B10"


def test_select_b13():
    breaker = BreakerSelector.select(13)

    assert breaker.designation == "B13"


def test_select_b16():
    breaker = BreakerSelector.select(16)

    assert breaker.designation == "B16"


def test_select_c20():
    breaker = BreakerSelector.select(20)

    assert breaker.designation == "C20"


def test_select_c32_three_phase():
    breaker = BreakerSelector.select(
        current=25,
        poles=3,
    )

    assert breaker.designation == "C32"


def test_unknown_rating():
    with pytest.raises(ValueError):
        BreakerSelector.select(80)