import pytest

from openep.domain.electrical.value_objects import (
    CrossSection,
)
from openep.services.voltage_drop_calculator import (
    VoltageDropCalculator,
)


def test_single_phase():
    calc = VoltageDropCalculator()

    drop = calc.calculate(
        operating_current=16,
        length_m=20,
        cross_section=CrossSection.from_mm2(2.5),
        nominal_voltage=230,
        phases=1,
    )

    assert drop.volts > 0
    assert drop.percent > 0


def test_three_phase():
    calc = VoltageDropCalculator()

    drop = calc.calculate(
        operating_current=32,
        length_m=40,
        cross_section=CrossSection.from_mm2(6),
        nominal_voltage=400,
        phases=3,
    )

    assert drop.volts > 0
    assert drop.percent > 0


def test_negative_current():
    calc = VoltageDropCalculator()

    with pytest.raises(ValueError):
        calc.calculate(
            operating_current=-1,
            length_m=10,
            cross_section=CrossSection.from_mm2(2.5),
            nominal_voltage=230,
        )


def test_invalid_phase():
    calc = VoltageDropCalculator()

    with pytest.raises(ValueError):
        calc.calculate(
            operating_current=10,
            length_m=10,
            cross_section=CrossSection.from_mm2(2.5),
            nominal_voltage=230,
            phases=2,
        )


def test_larger_cross_section_reduces_voltage_drop():
    calc = VoltageDropCalculator()

    small = calc.calculate(
        operating_current=25,
        length_m=30,
        cross_section=CrossSection.from_mm2(2.5),
        nominal_voltage=400,
        phases=3,
    )

    large = calc.calculate(
        operating_current=25,
        length_m=30,
        cross_section=CrossSection.from_mm2(10),
        nominal_voltage=400,
        phases=3,
    )

    assert large.volts < small.volts
    assert large.percent < small.percent