from openep.foundation.exceptions.building import (
    BuildingException,
    DuplicateFloorException,
    EmptyBuildingNameException,
)


def test_building_exception_inheritance():
    assert issubclass(BuildingException, Exception)


def test_empty_building_name_exception():
    exception = EmptyBuildingNameException()

    assert isinstance(exception, BuildingException)


def test_duplicate_floor_exception():
    exception = DuplicateFloorException()

    assert isinstance(exception, BuildingException)