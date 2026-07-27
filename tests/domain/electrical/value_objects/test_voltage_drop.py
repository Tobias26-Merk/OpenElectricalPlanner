import pytest

from openep.domain.electrical.value_objects import VoltageDrop


def test_create_voltage_drop():
    drop = VoltageDrop(
        volts=4.2,
        percent=1.83,
    )

    assert drop.volts == 4.2
    assert drop.percent == 1.83


def test_negative_voltage():
    with pytest.raises(ValueError):
        VoltageDrop(
            volts=-1,
            percent=0.5,
        )


def test_negative_percent():
    with pytest.raises(ValueError):
        VoltageDrop(
            volts=1,
            percent=-0.5,
        )


def test_within_limit():
    drop = VoltageDrop(
        volts=3.4,
        percent=1.5,
    )

    assert drop.within_limit(3.0)


def test_outside_limit():
    drop = VoltageDrop(
        volts=9,
        percent=4.2,
    )

    assert not drop.within_limit(3.0)


def test_string():
    drop = VoltageDrop(
        volts=4.6,
        percent=2.0,
    )

    assert str(drop) == "4.60 V (2.00 %)"