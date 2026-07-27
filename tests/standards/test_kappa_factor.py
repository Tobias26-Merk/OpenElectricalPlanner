from openep.standards.iec60909 import KappaFactor


def test_kappa_factor_returns_float():
    value = KappaFactor.calculate(
        resistance=0.10,
        reactance=0.40,
    )

    assert isinstance(value, float)


def test_kappa_factor_range():
    value = KappaFactor.calculate(
        resistance=0.10,
        reactance=0.40,
    )

    assert 1.0 < value < 2.0


def test_zero_reactance():
    assert KappaFactor.calculate(0.1, 0.0) == 2.0