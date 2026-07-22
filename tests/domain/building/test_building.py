import pytest

from openep.domain.building.building import Building
from openep.domain.building.floor import Floor
from openep.foundation.identifiers.entity_id import EntityId


def create_floor(number: int, name: str) -> Floor:
    return Floor(
        id=EntityId.new(),
        number=number,
        name=name,
    )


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

    floor = create_floor(0, "EG")

    building.add_floor(floor)

    assert building.floor_count == 1
    assert floor in building.floors


def test_remove_floor():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    floor = create_floor(0, "EG")

    building.add_floor(floor)
    building.remove_floor(floor)

    assert building.floor_count == 0


def test_duplicate_floor_object_raises():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    floor = create_floor(0, "EG")

    building.add_floor(floor)

    with pytest.raises(ValueError):
        building.add_floor(floor)


def test_duplicate_floor_number_raises():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    building.add_floor(create_floor(0, "EG"))

    with pytest.raises(ValueError):
        building.add_floor(create_floor(0, "Ground Floor"))


def test_get_floor():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    floor = create_floor(1, "OG")

    building.add_floor(floor)

    assert building.get_floor(1) == floor


def test_has_floor():
    building = Building(
        id=EntityId.new(),
        name="Wohnhaus",
    )

    building.add_floor(create_floor(2, "DG"))

    assert building.has_floor(2)
    assert not building.has_floor(3)


def test_empty_name_raises():
    with pytest.raises(ValueError):
        Building(
            id=EntityId.new(),
            name="",
        )