from openep.domain.electrical.protection import (
    Breaker,
    BreakerCharacteristic,
    PoleCount,
)
from openep.domain.electrical.value_objects import Current
from openep.foundation.identifiers.entity_id import EntityId


def create_breaker() -> Breaker:
    return Breaker(
        id=EntityId.new(),
        name="LS-F1",
        rated_current=Current.from_amperes(16),
        characteristic=BreakerCharacteristic.B,
        poles=PoleCount.ONE,
    )


def test_create_breaker():
    breaker = create_breaker()

    assert breaker.name == "LS-F1"
    assert breaker.rated_current.amperes == 16
    assert breaker.characteristic == BreakerCharacteristic.B
    assert breaker.poles == PoleCount.ONE


def test_breaker_designation():
    breaker = create_breaker()

    assert breaker.designation == "B16"


def test_breaker_string():
    breaker = create_breaker()

    assert str(breaker) == "B16 1-pole"


def test_single_phase_breaker():
    breaker = create_breaker()

    assert breaker.is_single_phase
    assert not breaker.is_three_phase


def test_three_phase_breaker():
    breaker = Breaker(
        id=EntityId.new(),
        name="LS-F2",
        rated_current=Current.from_amperes(32),
        characteristic=BreakerCharacteristic.C,
        poles=PoleCount.THREE,
    )

    assert breaker.is_three_phase
    assert not breaker.is_single_phase
    assert breaker.designation == "C32"
    assert str(breaker) == "C32 3-pole"