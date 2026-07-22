import pytest

from openep.domain.building.building import Building
from openep.domain.building.floor import Floor
from openep.foundation.exceptions.building import (
    DuplicateFloorException,
    EmptyBuildingNameException,
    FloorNotFoundException,
)
from openep.foundation.identifiers.entity_id import EntityId


def create_floor(number: int) -> Floor:
    return Floor(
        id=EntityId.new(),
        number=number,
        name=f"Floor {number}",
    )


def test_create_building():
    building = Building(
        id=EntityId.new(),
        name="Office",
    )

    assert building.name == "Office"
    assert building.floors == ()


def test_empty_building_name():
    with pytest.raises(EmptyBuildingNameException):
        Building(
            id=EntityId.new(),
            name="",
        )


def test_add_floor():
    building = Building(
        id=EntityId.new(),
        name="Office",
    )

    floor = create_floor(0)

    building.add_floor(floor)

    assert building.has_floor(0)


def test_duplicate_floor():
    building = Building(
        id=EntityId.new(),
        name="Office",
    )

    floor = create_floor(0)

    building.add_floor(floor)

    with pytest.raises(DuplicateFloorException):
        building.add_floor(create_floor(0))


def test_get_floor():
    building = Building(
        id=EntityId.new(),
        name="Office",
    )

    floor = create_floor(1)

    building.add_floor(floor)

    assert building.get_floor(1) is floor


def test_get_missing_floor():
    building = Building(
        id=EntityId.new(),
        name="Office",
    )

    with pytest.raises(FloorNotFoundException):
        building.get_floor(99)


def test_remove_floor():
    building = Building(
        id=EntityId.new(),
        name="Office",
    )

    floor = create_floor(0)

    building.add_floor(floor)
    building.remove_floor(0)

    assert not building.has_floor(0)


def test_remove_missing_floor():
    building = Building(
        id=EntityId.new(),
        name="Office",
    )

    with pytest.raises(FloorNotFoundException):
        building.remove_floor(5)