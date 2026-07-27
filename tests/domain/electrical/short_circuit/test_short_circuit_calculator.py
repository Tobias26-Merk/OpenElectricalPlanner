import pytest

from openep.domain.electrical.short_circuit import (
    ShortCircuitCalculator,
)
from openep.domain.electrical.source import (
    UtilitySource,
)


def test_short_circuit_calculation():
    source = UtilitySource(
        nominal_voltage_value=400,
        prospective_short_circuit_current=12000,
    )

    result = ShortCircuitCalculator.calculate(source)

    assert result.ik == pytest.approx(12000)
    assert result.nominal_voltage == 400
    assert result.source_impedance == pytest.approx(
        source.source_impedance
    )