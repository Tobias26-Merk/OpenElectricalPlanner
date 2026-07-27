from __future__ import annotations

import pytest

from openep.domain.electrical.calculation.voltage_drop import (
    VoltageDrop,
)


def test_voltage_drop_stores_values() -> None:
    drop = VoltageDrop(
        volts=5.4,
        percent=2.35,
    )

    assert drop.volts == pytest.approx(5.4)
    assert drop.percent == pytest.approx(2.35)


def test_value_returns_volts() -> None:
    drop = VoltageDrop(
        volts=3.2,
        percent=1.39,
    )

    assert drop.value == pytest.approx(3.2)


def test_float_returns_volts() -> None:
    drop = VoltageDrop(
        volts=7.5,
        percent=3.26,
    )

    assert float(drop) == pytest.approx(7.5)


def test_within_limit_true() -> None:
    drop = VoltageDrop(
        volts=4.8,
        percent=2.1,
    )

    assert drop.within_limit(3.0)


def test_within_limit_false() -> None:
    drop = VoltageDrop(
        volts=9.7,
        percent=4.2,
    )

    assert not drop.within_limit(3.0)


def test_negative_voltage_not_allowed() -> None:
    with pytest.raises(ValueError):
        VoltageDrop(
            volts=-1.0,
            percent=0.4,
        )


def test_negative_percent_not_allowed() -> None:
    with pytest.raises(ValueError):
        VoltageDrop(
            volts=1.0,
            percent=-0.4,
        )


def test_string_representation() -> None:
    drop = VoltageDrop(
        volts=4.53,
        percent=1.97,
    )

    assert str(drop) == "4.53 V (1.97 %)"