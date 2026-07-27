from openep.domain.electrical.short_circuit import (
    ShortCircuitCase,
)


def test_maximum_case():
    assert ShortCircuitCase.MAXIMUM.value == "maximum"


def test_minimum_case():
    assert ShortCircuitCase.MINIMUM.value == "minimum"