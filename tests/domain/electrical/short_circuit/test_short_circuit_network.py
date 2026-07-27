import pytest

from openep.domain.electrical.short_circuit import (
    EquivalentImpedance,
    Impedance,
    ShortCircuitNetwork,
)


def test_short_circuit_current():
    network = ShortCircuitNetwork(
        nominal_voltage=400,
        equivalent_impedance=EquivalentImpedance.from_impedance(
            Impedance(
                resistance=0.02,
                reactance=0.04,
            )
        ),
    )

    expected = (
        400
        / (
            (3**0.5)
            * network.impedance
        )
    )

    assert network.short_circuit_current == pytest.approx(
        expected
    )