import pytest

from openep.domain.electrical.value_objects import (
    Admittance,
    Conductance,
    Susceptance,
)


def test_create_admittance():
    admittance = Admittance(
        conductance=Conductance(5.0),
        susceptance=Susceptance(3.0),
    )

    assert admittance.conductance.siemens == pytest.approx(5.0)
    assert admittance.susceptance.siemens == pytest.approx(3.0)


def test_default_susceptance():
    admittance = Admittance(
        conductance=Conductance(2.0),
    )

    assert admittance.susceptance.siemens == pytest.approx(0.0)


def test_admittance_is_immutable():
    admittance = Admittance(
        conductance=Conductance(2.0),
    )

    with pytest.raises(AttributeError):
        admittance.conductance = Conductance(3.0)


def test_admittance_magnitude():
    admittance = Admittance(
        conductance=Conductance(3.0),
        susceptance=Susceptance(4.0),
    )

    assert admittance.magnitude == pytest.approx(5.0)


def test_add_admittance():
    result = (
        Admittance(
            conductance=Conductance(2.0),
            susceptance=Susceptance(1.0),
        )
        + Admittance(
            conductance=Conductance(3.0),
            susceptance=Susceptance(2.0),
        )
    )

    assert result.conductance.siemens == pytest.approx(5.0)
    assert result.susceptance.siemens == pytest.approx(3.0)


def test_admittance_string():
    admittance = Admittance(
        conductance=Conductance(2.5),
        susceptance=Susceptance(1.5),
    )

    assert str(admittance) == "2.5 S + j1.5 S"