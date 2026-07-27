import pytest

from openep.domain.electrical.value_objects import ApparentPower


def test_create_from_va():
    power = ApparentPower.from_va(500)

    assert power.to_va() == pytest.approx(500)


def test_create_from_kva():
    power = ApparentPower.from_kva(5)

    assert power.to_va() == pytest.approx(5000)
    assert power.to_kva() == pytest.approx(5)


def test_negative_power():
    with pytest.raises(ValueError):
        ApparentPower.from_va(-1)

    with pytest.raises(ValueError):
        ApparentPower.from_kva(-1)


def test_apparent_power_is_immutable():
    power = ApparentPower.from_va(100)

    with pytest.raises(AttributeError):
        power.volt_amperes = 200


def test_float_conversion():
    power = ApparentPower.from_va(250)

    assert float(power) == pytest.approx(250)


def test_string_va():
    power = ApparentPower.from_va(500)

    assert str(power) == "500 VA"


def test_string_kva():
    power = ApparentPower.from_kva(5)

    assert str(power) == "5 kVA"