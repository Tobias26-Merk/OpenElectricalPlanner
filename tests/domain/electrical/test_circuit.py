from openep.domain.building.room import Room
from openep.domain.electrical.catalog import OutletCatalog
from openep.domain.electrical.circuit import Circuit
from openep.domain.electrical.device_location import DeviceLocation
from openep.domain.electrical.mount_type import MountType
from openep.domain.electrical.outlet import Outlet
from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


def create_room() -> Room:
    return Room(
        id=EntityId.new(),
        name="Living Room",
        boundary=BoundingBox(
            Point.origin(),
            Point(
                Length.from_meters(5),
                Length.from_meters(4),
            ),
        ),
    )


def create_location(room: Room) -> DeviceLocation:
    return DeviceLocation(
        room=room,
        position=Point(
            Length.from_meters(2),
            Length.from_meters(2),
        ),
        mount_type=MountType.WALL,
        mounting_height=Length.from_meters(0.30),
        rotation=0.0,
    )


def create_outlet(room: Room) -> Outlet:
    return Outlet(
        id=EntityId.new(),
        name="Socket",
        location=create_location(room),
        electrical_rating=OutletCatalog.schuko(),
    )


def test_create_circuit():
    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    assert circuit.name == "F1"
    assert circuit.device_count == 0
    assert circuit.is_empty
    assert not circuit.has_breaker
    assert not circuit.has_cable


def test_add_device():
    room = create_room()

    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    outlet = create_outlet(room)

    circuit.add_device(outlet)

    assert circuit.device_count == 1
    assert outlet in circuit.devices
    assert not circuit.is_empty


def test_remove_device():
    room = create_room()

    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    outlet = create_outlet(room)

    circuit.add_device(outlet)
    circuit.remove_device(outlet)

    assert circuit.device_count == 0
    assert circuit.is_empty


def test_clear_devices():
    room = create_room()

    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    circuit.add_device(create_outlet(room))
    circuit.add_device(create_outlet(room))

    assert circuit.device_count == 2

    circuit.clear_devices()

    assert circuit.device_count == 0
    assert circuit.is_empty


def test_prevent_duplicate_devices():
    room = create_room()

    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    outlet = create_outlet(room)

    circuit.add_device(outlet)
    circuit.add_device(outlet)

    assert circuit.device_count == 1