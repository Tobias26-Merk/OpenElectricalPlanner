import pytest

from openep.domain.electrical.value_objects import Resistance


def test_create_resistance():

    r = Resistance(1.5)

    assert r.ohms == 1.5


def test_from_ohms():

    r = Resistance.from_ohms(2.7)

    assert r.to_ohms() == 2.7


def test_zero_resistance():

    r = Resistance(0)

    assert r.to_ohms() == 0


def test_negative_resistance():

    with pytest.raises(ValueError):
        Resistance(-1)


def test_string_representation():

    r = Resistance(0.178)

    assert str(r) == "0.178 Ω"