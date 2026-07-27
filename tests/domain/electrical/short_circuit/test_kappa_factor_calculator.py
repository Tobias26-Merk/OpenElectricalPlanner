import math

import pytest

from openep.domain.electrical.short_circuit import (
    KappaFactorCalculator,
)
from openep.domain.electrical.value_objects import (
    KappaFactor,
)


def test_calculate_kappa_factor():
    factor = KappaFactorCalculator.calculate(
        x_over_r_ratio=10.0,
    )

    assert isinstance(
        factor,
        KappaFactor,
    )

    expected = (
        1.02
        + 0.98
        * math.exp(-3.0 / 10.0)
    )

    assert float(factor) == pytest.approx(expected)