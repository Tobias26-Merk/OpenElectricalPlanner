from math import isclose

from openep.domain.electrical.cable import ElectricalCable


def test_unsized_cable_has_zero_resistance():

    cable = ElectricalCable()

    assert cable.resistance == 0.0


def test_resistance():

    cable = ElectricalCable(
        length=100,
        cross_section=10,
    )

    assert isclose(
        cable.resistance,
        0.178,
        rel_tol=1e-6,
    )


def test_reactance():

    cable = ElectricalCable(length=100)

    assert isclose(
        cable.reactance,
        0.008,
        rel_tol=1e-6,
    )


def test_impedance():

    cable = ElectricalCable(
        length=100,
        cross_section=10,
    )

    assert cable.impedance > cable.reactance

    assert cable.impedance > cable.resistance