import pytest

from openep.domain.electrical.short_circuit import (
    EquivalentImpedance,
    Impedance,
)


def test_series_impedance():
    z1 = EquivalentImpedance.from_impedance(
        Impedance(
            resistance=0.10,
            reactance=0.20,
        )
    )

    z2 = EquivalentImpedance.from_impedance(
        Impedance(
            resistance=0.05,
            reactance=0.10,
        )
    )

    total = z1.series(z2)

    assert total.impedance.resistance == pytest.approx(0.15)
    assert total.impedance.reactance == pytest.approx(0.30)


def test_magnitude():
    eq = EquivalentImpedance.from_impedance(
        Impedance(
            resistance=0.3,
            reactance=0.4,
        )
    )

    assert eq.magnitude == pytest.approx(0.5)