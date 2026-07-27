import pytest

from openep.domain.electrical.value_objects import Conductance


def test_create_conductance():
    conductance = Conductance(1.5)

    assert conductance.siemens == pytest.approx(1.5)


def test_conductance_is_immutable():
    conductance = Conductance(1.5)

    with pytest.raises(AttributeError):
        conductance.siemens = 2.0


def test_negative_conductance():
    with pytest.raises(ValueError):
        Conductance(-1)


def test_add_conductance():
    value = Conductance(1.5) + Conductance(2.5)

    assert value.siemens == pytest.approx(4.0)


def test_subtract_conductance():
    value = Conductance(5.0) - Conductance(2.0)

    assert value.siemens == pytest.approx(3.0)


def test_subtract_conductance_below_zero():
    with pytest.raises(ValueError):
        Conductance(2.0) - Conductance(3.0)


def test_multiply_conductance():
    value = Conductance(2.0) * 3

    assert value.siemens == pytest.approx(6.0)


def test_divide_conductance():
    value = Conductance(6.0) / 2

    assert value.siemens == pytest.approx(3.0)


def test_divide_conductance_by_zero():
    with pytest.raises(ZeroDivisionError):
        Conductance(6.0) / 0


def test_conductance_string():
    conductance = Conductance(1.5)

    assert str(conductance) == "1.5 S"