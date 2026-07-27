from openep.domain.building.room import Room
from openep.domain.electrical.circuit import Circuit
from openep.domain.electrical.device import Device
from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.device_type import DeviceType
from openep.domain.electrical.mount_type import MountType
from openep.domain.electrical.value_objects import (
    ApparentPower,
    Load,
    PowerFactor,
)
from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length

from openep.rules import (
    CableRule,
    ConnectedLoadRule,
    OperatingCurrentRule,
    RuleContext,
)


def create_room() -> Room:
    return Room(
        id=EntityId.new(),
        name="Test Room",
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


def test_cable_rule_selects_cable():
    circuit = Circuit(
        id=EntityId.new(),
        name="C1",
    )

    circuit.add_device(create_device(3000))

    context = RuleContext(circuit)

    ConnectedLoadRule().execute(context)
    OperatingCurrentRule().execute(context)
    CableRule().execute(context)

    assert context.result.cable is not None
    assert context.result.cable is context.get("cable")