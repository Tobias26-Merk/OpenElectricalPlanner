import math

import pytest

from openep.domain.electrical.source import TransformerSource


def test_transformer_impedance():
    trafo = TransformerSource(
        rated_power_va=630000,
        primary_voltage=20000,
        secondary_voltage=400,
        uk_percent=6,
    )

    expected = (400**2 / 630000) * 0.06

    assert trafo.source_impedance == pytest.approx(expected)


def test_short_circuit_current():
    trafo = TransformerSource(
        rated_power_va=630000,
        primary_voltage=20000,
        secondary_voltage=400,
        uk_percent=6,
    )

    expected = (
        400
        / (
            math.sqrt(3)
            * trafo.source_impedance
        )
    )

    assert trafo.short_circuit_current == pytest.approx(
        expected
    )


def test_invalid_power():
    with pytest.raises(ValueError):
        TransformerSource(
            rated_power_va=0,
            primary_voltage=20000,
            secondary_voltage=400,
            uk_percent=6,
        ).source_impedance


def test_invalid_uk():
    with pytest.raises(ValueError):
        TransformerSource(
            rated_power_va=630000,
            primary_voltage=20000,
            secondary_voltage=400,
            uk_percent=0,
        ).source_impedance