import pytest

from openep.domain.electrical.value_objects import (
    PeakShortCircuitCurrent,
)


def test_create_peak_short_circuit_current():
    current = PeakShortCircuitCurrent.from_amperes(
        12500.0
    )

    assert current.to_amperes() == pytest.approx(
        12500.0
    )


def test_float_conversion():
    current = PeakShortCircuitCurrent.from_amperes(
        10000.0
    )

    assert float(current) == pytest.approx(
        10000.0
    )


def test_string_representation():
    current = PeakShortCircuitCurrent.from_amperes(
        12500.0
    )

    assert str(current) == "12500 A"


def test_reject_negative():
    with pytest.raises(ValueError):
        PeakShortCircuitCurrent.from_amperes(
            -1.0
        )