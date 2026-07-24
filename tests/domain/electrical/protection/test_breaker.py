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
        name="QF1",
        rated_current=Current.from_amperes(16),
        characteristic=BreakerCharacteristic.B,
        poles=PoleCount.ONE,
    )


def test_designation():
    breaker = create_breaker()

    assert breaker.designation == "B16"


def test_single_phase():
    breaker = create_breaker()

    assert breaker.is_single_phase
    assert not breaker.is_three_phase


def test_three_phase():
    breaker = Breaker(
        id=EntityId.new(),
        name="QF2",
        rated_current=Current.from_amperes(32),
        characteristic=BreakerCharacteristic.C,
        poles=PoleCount.THREE,
    )

    assert breaker.designation == "C32"
    assert breaker.is_three_phase
    assert not breaker.is_single_phase


def test_string():
    breaker = create_breaker()

    assert str(breaker) == "B16 1-pole"