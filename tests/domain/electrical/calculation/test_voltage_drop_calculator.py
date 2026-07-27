from __future__ import annotations

import pytest

from openep.domain.electrical.calculation.voltage_drop import (
    VoltageDrop,
)
from openep.domain.electrical.calculation.voltage_drop_calculator import (
    VoltageDropCalculator,
)


def test_calculate_returns_voltage_drop() -> None:
    result = VoltageDropCalculator.calculate(
        current=16.0,
        length_m=20.0,
        cross_section_mm2=2.5,
    )

    assert isinstance(result, VoltageDrop)


def test_voltage_drop_is_calculated_correctly() -> None:
    result = VoltageDropCalculator.calculate(
        current=16.0,
        length_m=20.0,
        cross_section_mm2=2.5,
    )

    expected = (
        2
        * 20.0
        * 16.0
        * VoltageDropCalculator.COPPER_RESISTIVITY
        / 2.5
    )

    assert result.volts == pytest.approx(expected)


def test_voltage_drop_percentage_is_calculated_correctly() -> None:
    result = VoltageDropCalculator.calculate(
        current=16.0,
        length_m=20.0,
        cross_section_mm2=2.5,
        nominal_voltage=230.0,
    )

    expected = (
        (
            2
            * 20.0
            * 16.0
            * VoltageDropCalculator.COPPER_RESISTIVITY
            / 2.5
        )
        / 230.0
        * 100
    )

    assert result.percent == pytest.approx(expected)


def test_backward_compatible_voltage_drop() -> None:
    value = VoltageDropCalculator.voltage_drop(
        current=16.0,
        length_m=20.0,
        cross_section_mm2=2.5,
    )

    expected = (
        2
        * 20.0
        * 16.0
        * VoltageDropCalculator.COPPER_RESISTIVITY
        / 2.5
    )

    assert value == pytest.approx(expected)


def test_backward_compatible_voltage_drop_percent() -> None:
    value = VoltageDropCalculator.voltage_drop_percent(
        current=16.0,
        length_m=20.0,
        cross_section_mm2=2.5,
        nominal_voltage=230.0,
    )

    expected = (
        (
            2
            * 20.0
            * 16.0
            * VoltageDropCalculator.COPPER_RESISTIVITY
            / 2.5
        )
        / 230.0
        * 100
    )

    assert value == pytest.approx(expected)


@pytest.mark.parametrize(
    "current,length,cross_section",
    [
        (-1.0, 10.0, 2.5),
        (10.0, -1.0, 2.5),
        (10.0, 10.0, 0.0),
        (10.0, 10.0, -2.5),
    ],
)
def test_invalid_parameters_raise_value_error(
    current: float,
    length: float,
    cross_section: float,
) -> None:
    with pytest.raises(ValueError):
        VoltageDropCalculator.calculate(
            current=current,
            length_m=length,
            cross_section_mm2=cross_section,
        )


def test_invalid_nominal_voltage_raises_value_error() -> None:
    with pytest.raises(ValueError):
        VoltageDropCalculator.calculate(
            current=16.0,
            length_m=20.0,
            cross_section_mm2=2.5,
            nominal_voltage=0.0,
        )