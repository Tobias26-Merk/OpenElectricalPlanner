import math

import pytest

from openep.domain.electrical.calculation.three_phase_calculator import (
    ThreePhaseCalculator,
)


def test_single_phase_current():
    current = ThreePhaseCalculator.single_phase_current(
        power_w=2300,
    )

    assert current == pytest.approx(10.0)


def test_three_phase_current():
    current = ThreePhaseCalculator.three_phase_current(
        power_w=11000,
    )

    expected = 11000 / (
        math.sqrt(3) * 400
    )

    assert current == pytest.approx(expected)


def test_apparent_power_single_phase():
    power = ThreePhaseCalculator.apparent_power(
        current_a=10,
        voltage_v=230,
        phases=1,
    )

    assert power == pytest.approx(2300)


def test_apparent_power_three_phase():
    power = ThreePhaseCalculator.apparent_power(
        current_a=16,
        voltage_v=400,
        phases=3,
    )

    expected = (
        math.sqrt(3)
        * 400
        * 16
    )

    assert power == pytest.approx(expected)


@pytest.mark.parametrize(
    "power",
    [-1],
)
def test_negative_power(power):
    with pytest.raises(ValueError):
        ThreePhaseCalculator.single_phase_current(
            power_w=power,
        )


@pytest.mark.parametrize(
    "phases",
    [0, 2, 4],
)
def test_invalid_phase_count(phases):
    with pytest.raises(ValueError):
        ThreePhaseCalculator.apparent_power(
            current_a=10,
            voltage_v=400,
            phases=phases,
        )