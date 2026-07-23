from openep.domain.electrical.protection import (
    Breaker,
    BreakerCharacteristic,
    PoleCount,
)
from openep.domain.electrical.value_objects import Current
from openep.foundation.identifiers.entity_id import EntityId


def test_create_breaker():
    breaker = Breaker(
        id=EntityId.new(),
        name="LS-F1",
        rated_current=Current.from_amperes(16),
        characteristic=BreakerCharacteristic.B,
        poles=PoleCount.ONE,
    )

    assert breaker.name == "LS-F1"
    assert breaker.rated_current.amperes == 16
    assert breaker.characteristic == BreakerCharacteristic.B
    assert breaker.poles == PoleCount.ONE


def test_breaker_string():
    breaker = Breaker(
        id=EntityId.new(),
        name="LS-F1",
        rated_current=Current.from_amperes(16),
        characteristic=BreakerCharacteristic.B,
        poles=PoleCount.ONE,
    )

    assert str(breaker) == "B16 1-pole"