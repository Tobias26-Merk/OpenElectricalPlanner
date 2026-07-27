from openep.domain.electrical.network import Line
from openep.domain.electrical.value_objects import (
    Impedance,
    Length,
    Resistance,
    Reactance,
)


def test_line_impedance():
    line = Line(
        name="L1",
        length=Length.from_meters(100),
        resistance=Resistance.from_ohms(0.02),
        reactance=Reactance.from_ohms(0.01),
    )

    impedance = line.impedance

    assert isinstance(impedance, Impedance)
    assert impedance.resistance.to_ohms() == 0.02
    assert impedance.reactance.to_ohms() == 0.01