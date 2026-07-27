from openep.domain.building.room import Room
from openep.domain.electrical.calculation.load_calculator import (
    LoadCalculator,
)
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


class DummyCircuit:
    def __init__(self):
        self.devices = []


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
        name=f"Load {power_va}",
        device_type=DeviceType.OUTLET,
        location=create_location(room),
        load=Load(
            apparent_power=ApparentPower.from_va(power_va),
            power_factor=PowerFactor(1.0),
        ),
    )


def test_connected_load():
    circuit = DummyCircuit()

    circuit.devices.append(create_device(100))
    circuit.devices.append(create_device(250))
    circuit.devices.append(create_device(150))

    assert LoadCalculator.connected_load(circuit) == 500


def test_operating_current():
    current = LoadCalculator.operating_current(
        power_watts=2300,
        voltage=230,
    )

    assert round(current, 2) == 10.0


def test_zero_voltage():
    import pytest

    with pytest.raises(ValueError):
        LoadCalculator.operating_current(
            1000,
            voltage=0,
        )