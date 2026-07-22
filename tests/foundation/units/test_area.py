from openep.foundation.units.area import Area
from openep.foundation.units.length import Length


def test_create_area():
    area = Area.from_square_meters(25)

    assert area.to_square_meters() == 25


def test_add_areas():
    a = Area.from_square_meters(10)
    b = Area.from_square_meters(5)

    c = a + b

    assert c.to_square_meters() == 15


def test_length_multiplication_returns_area():
    width = Length.from_meters(5)
    depth = Length.from_meters(4)

    area = width * depth

    assert area.to_square_meters() == 20