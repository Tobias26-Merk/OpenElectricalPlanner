import pytest

from openep.domain.electrical.value_objects import (
    KappaFactor,
)


def test_create_kappa_factor():
    factor = KappaFactor(1.8)

    assert float(factor) == pytest.approx(1.8)


def test_string_representation():
    assert str(KappaFactor(1.8)) == "1.8"


def test_reject_zero():
    with pytest.raises(ValueError):
        KappaFactor(0.0)


def test_reject_negative():
    with pytest.raises(ValueError):
        KappaFactor(-1.0)