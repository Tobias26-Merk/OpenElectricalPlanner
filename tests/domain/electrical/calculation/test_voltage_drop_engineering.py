import pytest

from openep.domain.electrical.calculation.voltage_drop_calculator import (
    VoltageDropCalculator,
)


def test_voltage_drop():

    drop = VoltageDropCalculator.voltage_drop(
        current=16,
        length_m=25,
        cross_section_mm2=2.5,
    )

    assert round(drop, 2) == 5.60


def test_voltage_drop_percent():

    percent = VoltageDropCalculator.voltage_drop_percent(
        current=16,
        length_m=25,
        cross_section_mm2=2.5,
    )

    assert round(percent, 2) == 2.43


def test_negative_current():

    with pytest.raises(ValueError):
        VoltageDropCalculator.voltage_drop(
            current=-1,
            length_m=10,
            cross_section_mm2=2.5,
        )


def test_negative_length():

    with pytest.raises(ValueError):
        VoltageDropCalculator.voltage_drop(
            current=10,
            length_m=-5,
            cross_section_mm2=2.5,
        )


def test_invalid_cross_section():

    with pytest.raises(ValueError):
        VoltageDropCalculator.voltage_drop(
            current=10,
            length_m=20,
            cross_section_mm2=0,
        )