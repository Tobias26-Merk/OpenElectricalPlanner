from openep.foundation.geometry.two_d.bounding_box import BoundingBox
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.length import Length


def test_width():
    box = BoundingBox(
        Point.origin(),
        Point(
            Length.from_meters(4),
            Length.from_meters(3),
        ),
    )

    assert box.width.to_meters() == 4


def test_height():
    box = BoundingBox(
        Point.origin(),
        Point(
            Length.from_meters(4),
            Length.from_meters(3),
        ),
    )

    assert box.height.to_meters() == 3


def test_area():
    box = BoundingBox(
        Point.origin(),
        Point(
            Length.from_meters(4),
            Length.from_meters(3),
        ),
    )

    assert box.area.to_square_meters() == 12


def test_center():
    box = BoundingBox(
        Point.origin(),
        Point(
            Length.from_meters(4),
            Length.from_meters(2),
        ),
    )

    center = box.center

    assert center.x.to_meters() == 2
    assert center.y.to_meters() == 1


def test_contains():
    box = BoundingBox(
        Point.origin(),
        Point(
            Length.from_meters(5),
            Length.from_meters(5),
        ),
    )

    point = Point(
        Length.from_meters(2),
        Length.from_meters(3),
    )

    assert box.contains(point)


def test_not_contains():
    box = BoundingBox(
        Point.origin(),
        Point(
            Length.from_meters(5),
            Length.from_meters(5),
        ),
    )

    point = Point(
        Length.from_meters(8),
        Length.from_meters(3),
    )

    assert not box.contains(point)