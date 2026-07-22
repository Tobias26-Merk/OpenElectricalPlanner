import pytest

from openep.domain.building.building import Building
from openep.foundation.identifiers.entity_id import EntityId


class DummyFloor:
    pass


def test_new_building_has_no_floors():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    assert building.floor_count == 0


def test_add_floor():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    floor = DummyFloor()

    building.add_floor(floor)

    assert building.floor_count == 1
    assert floor in building.floors


def test_remove_floor():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    floor = DummyFloor()

    building.add_floor(floor)
    building.remove_floor(floor)

    assert building.floor_count == 0


def test_duplicate_floor_raises():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    floor = DummyFloor()

    building.add_floor(floor)

    with pytest.raises(ValueError):
        building.add_floor(floor)


def test_name_is_stored():
    building = Building(
        id=EntityId.new(),
        name="Tesla Factory",
    )

    assert building.name == "Tesla Factory"