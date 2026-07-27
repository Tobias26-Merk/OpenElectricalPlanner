import pytest

from openep.domain.electrical.value_objects import Susceptance


def test_create_susceptance():
    susceptance = Susceptance(1.5)

    assert susceptance.siemens == pytest.approx(1.5)


def test_susceptance_is_immutable():
    susceptance = Susceptance(1.5)

    with pytest.raises(AttributeError):
        susceptance.siemens = 2.0


def test_negative_susceptance():
    with pytest.raises(ValueError):
        Susceptance(-1)


def test_add_susceptance():
    value = Susceptance(1.5) + Susceptance(2.5)

    assert value.siemens == pytest.approx(4.0)


def test_subtract_susceptance():
    value = Susceptance(5.0) - Susceptance(2.0)

    assert value.siemens == pytest.approx(3.0)


def test_subtract_susceptance_below_zero():
    with pytest.raises(ValueError):
        Susceptance(2.0) - Susceptance(3.0)


def test_multiply_susceptance():
    value = Susceptance(2.0) * 3

    assert value.siemens == pytest.approx(6.0)


def test_divide_susceptance():
    value = Susceptance(6.0) / 2

    assert value.siemens == pytest.approx(3.0)


def test_divide_susceptance_by_zero():
    with pytest.raises(ZeroDivisionError):
        Susceptance(6.0) / 0


def test_susceptance_string():
    susceptance = Susceptance(1.5)

    assert str(susceptance) == "1.5 S"