import math

from openep.domain.electrical.value_objects import (
    Impedance,
    Reactance,
    Resistance,
)


def test_impedance():

    impedance = Impedance(
        resistance=Resistance(0.3),
        reactance=Reactance(0.4),
    )

    assert math.isclose(
        impedance.magnitude,
        0.5,
    )


def test_resistance():

    impedance = Impedance(
        Resistance(1.0),
        Reactance(2.0),
    )

    assert impedance.resistance.ohms == 1.0


def test_reactance():

    impedance = Impedance(
        Resistance(1.0),
        Reactance(2.0),
    )

    assert impedance.reactance.ohms == 2.0