from openep.domain.electrical.short_circuit import TheveninEquivalent
from openep.domain.electrical.value_objects import (
    Impedance,
    Reactance,
    Resistance,
)


def test_create_thevenin_equivalent():
    impedance = Impedance(
        Resistance.from_ohms(0.15),
        Reactance.from_ohms(0.30),
    )

    equivalent = TheveninEquivalent(
        impedance=impedance,
    )

    assert equivalent.impedance == impedance


def test_thevenin_impedance_magnitude():
    impedance = Impedance(
        Resistance.from_ohms(3.0),
        Reactance.from_ohms(4.0),
    )

    equivalent = TheveninEquivalent(
        impedance=impedance,
    )

    assert equivalent.impedance.magnitude == 5.0