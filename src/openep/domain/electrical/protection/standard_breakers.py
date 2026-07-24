from __future__ import annotations

from openep.domain.electrical.protection.breaker import Breaker
from openep.domain.electrical.protection.breaker_characteristic import (
    BreakerCharacteristic,
)
from openep.domain.electrical.protection.pole_count import PoleCount
from openep.domain.electrical.value_objects import Current
from openep.foundation.identifiers.entity_id import EntityId


def b10() -> Breaker:
    return Breaker(
        id=EntityId.new(),
        name="B10",
        rated_current=Current.from_amperes(10),
        characteristic=BreakerCharacteristic.B,
        poles=PoleCount.ONE,
    )


def b13() -> Breaker:
    return Breaker(
        id=EntityId.new(),
        name="B13",
        rated_current=Current.from_amperes(13),
        characteristic=BreakerCharacteristic.B,
        poles=PoleCount.ONE,
    )


def b16() -> Breaker:
    return Breaker(
        id=EntityId.new(),
        name="B16",
        rated_current=Current.from_amperes(16),
        characteristic=BreakerCharacteristic.B,
        poles=PoleCount.ONE,
    )


def c16() -> Breaker:
    return Breaker(
        id=EntityId.new(),
        name="C16",
        rated_current=Current.from_amperes(16),
        characteristic=BreakerCharacteristic.C,
        poles=PoleCount.ONE,
    )


def c20() -> Breaker:
    return Breaker(
        id=EntityId.new(),
        name="C20",
        rated_current=Current.from_amperes(20),
        characteristic=BreakerCharacteristic.C,
        poles=PoleCount.ONE,
    )


def c32_3p() -> Breaker:
    return Breaker(
        id=EntityId.new(),
        name="C32",
        rated_current=Current.from_amperes(32),
        characteristic=BreakerCharacteristic.C,
        poles=PoleCount.THREE,
    )