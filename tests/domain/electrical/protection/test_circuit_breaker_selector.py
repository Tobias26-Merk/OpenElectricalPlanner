from openep.domain.building.room import Room
from openep.domain.electrical.circuit import Circuit
from openep.domain.electrical.device import Device
from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.device_type import DeviceType
from openep.domain.electrical.mount_type import MountType
from openep.domain.electrical.protection.circuit_breaker_selector import (
    CircuitBreakerSelector,
)
from openep.domain.electrical.value_objects import (
    ApparentPower,
    Load,
    PowerFactor,
)
from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


def create_room() -> Room:
    return Room(
        id=EntityId.new(),
        name="Test",
        boundary=BoundingBox(
            Point.origin(),
            Point(
                Length.from_meters(5),
                Length.from_meters(5),
            ),
        ),
    )


def create_location(room: Room) -> DeviceLocation:
    return DeviceLocation(
        room=room,
        position=Point(
            Length.from_meters(1),
            Length.from_meters(1),
        ),
        mount_type=MountType.WALL,
        mounting_height=Length.from_meters(1.10),
        rotation=0.0,
    )


def create_device(power_va: float) -> Device:
    room = create_room()

    return Device(
        id=EntityId.new(),
        name="Steckdose",
        device_type=DeviceType.OUTLET,
        location=create_location(room),
        load=Load(
            apparent_power=ApparentPower.from_va(power_va),
            power_factor=PowerFactor(1.0),
        ),
    )


def create_circuit(power_va: float) -> Circuit:
    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    circuit.add_device(create_device(power_va))

    return circuit


def test_select_b10():
    breaker = CircuitBreakerSelector.select(
        create_circuit(1000)
    )

    assert breaker.name == "B10"


def test_select_b16():
    breaker = CircuitBreakerSelector.select(
        create_circuit(3000)
    )

    assert breaker.name == "B16"


def test_select_c20():
    breaker = CircuitBreakerSelector.select(
        create_circuit(4200)
    )

    assert breaker.name == "C20"