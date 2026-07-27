import pytest

from openep.domain.electrical.calculation.power_calculator import (
    PowerCalculator,
)


def test_active_power():
    assert (
        PowerCalculator.active_power(
            apparent_power_va=1000,
            power_factor=0.8,
        )
        == pytest.approx(800)
    )


def test_apparent_power():
    assert (
        PowerCalculator.apparent_power(
            active_power_w=800,
            power_factor=0.8,
        )
        == pytest.approx(1000)
    )


def test_reactive_power():
    q = PowerCalculator.reactive_power(
        active_power_w=1000,
        power_factor=0.8,
    )

    assert q == pytest.approx(750.0, abs=1.0)


@pytest.mark.parametrize("pf", [0, -1, 1.1])
def test_invalid_power_factor(pf):
    with pytest.raises(ValueError):
        PowerCalculator.apparent_power(
            active_power_w=1000,
            power_factor=pf,
        )