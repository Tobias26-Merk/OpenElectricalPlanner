from openep.domain.electrical.protection import (
    Breaker,
    BreakerCharacteristic,
    BreakerSelector,
    PoleCount,
    b16,
)


def test_package_exports():
    assert Breaker is not None
    assert BreakerCharacteristic is not None
    assert PoleCount is not None
    assert BreakerSelector is not None

    breaker = b16()

    assert breaker.designation == "B16"