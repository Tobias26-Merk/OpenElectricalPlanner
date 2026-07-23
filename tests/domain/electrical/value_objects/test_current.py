import pytest

from openep.domain.electrical.value_objects import Current


def test_create_current():
    current = Current.from_amperes(16)

    assert current.to_amperes() == pytest.approx(16)


def test_create_small_current():
    current = Current.from_amperes(0.5)

    assert current.to_amperes() == pytest.approx(0.5)


def test_current_is_immutable():
    current = Current.from_amperes(16)

    with pytest.raises(AttributeError):
        current.amperes = 32


def test_negative_current():
    with pytest.raises(ValueError):
        Current.from_amperes(-1)


def test_zero_current():
    with pytest.raises(ValueError):
        Current.from_amperes(0)


def test_current_string():
    current = Current.from_amperes(16)

    assert str(current) == "16 A"