import pytest

from openep.domain.electrical.value_objects import Frequency


def test_create_frequency():
    frequency = Frequency.from_hertz(50)

    assert frequency.to_hertz() == pytest.approx(50)


def test_create_sixty_hertz():
    frequency = Frequency.from_hertz(60)

    assert frequency.to_hertz() == pytest.approx(60)


def test_frequency_is_immutable():
    frequency = Frequency.from_hertz(50)

    with pytest.raises(AttributeError):
        frequency.hertz = 60


def test_negative_frequency():
    with pytest.raises(ValueError):
        Frequency.from_hertz(-1)


def test_zero_frequency():
    with pytest.raises(ValueError):
        Frequency.from_hertz(0)


def test_frequency_string():
    frequency = Frequency.from_hertz(50)

    assert str(frequency) == "50 Hz"