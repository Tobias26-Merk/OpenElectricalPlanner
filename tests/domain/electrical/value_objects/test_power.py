import pytest

from openep.domain.electrical.value_objects import Power


def test_create_from_watts():
    power = Power.from_watts(500)

    assert power.watts == 500
    assert power.kw == 0.5


def test_create_from_kw():
    power = Power.from_kw(2.5)

    assert power.watts == 2500
    assert power.kw == 2.5


def test_negative_power():
    with pytest.raises(ValueError):
        Power.from_watts(-1)


def test_string_watts():
    assert str(Power.from_watts(800)) == "800 W"


def test_string_kw():
    assert str(Power.from_kw(2.5)) == "2.5 kW"