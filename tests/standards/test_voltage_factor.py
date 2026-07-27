from openep.standards.iec60909.voltage_factor import (
    ShortCircuitCase,
    VoltageFactor,
)


def test_maximum_voltage_factor():
    assert (
        VoltageFactor.value(
            ShortCircuitCase.MAXIMUM
        )
        == 1.10
    )


def test_minimum_voltage_factor():
    assert (
        VoltageFactor.value(
            ShortCircuitCase.MINIMUM
        )
        == 0.95
    )