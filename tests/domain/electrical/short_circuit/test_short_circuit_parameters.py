from openep.domain.electrical.short_circuit import (
    ShortCircuitParameters,
)
from openep.standards.iec60909 import ShortCircuitCase


def test_default_parameters():
    params = ShortCircuitParameters()

    assert params.case is None
    assert params.clearing_time == 1.0
    assert params.frequency == 50.0


def test_custom_parameters():
    params = ShortCircuitParameters(
        case=ShortCircuitCase.MAXIMUM,
        clearing_time=0.2,
        frequency=60.0,
    )

    assert params.case is ShortCircuitCase.MAXIMUM
    assert params.clearing_time == 0.2
    assert params.frequency == 60.0