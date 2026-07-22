from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.length import Length


def test_origin():
    p = Point.origin()

    assert p.x.to_millimeters() == 0
    assert p.y.to_millimeters() == 0


def test_translate():
    p = Point.origin()

    moved = p.translate(
        Length.from_meters(2),
        Length.from_meters(3),
    )

    assert moved.x.to_meters() == 2
    assert moved.y.to_meters() == 3


def test_distance():
    p1 = Point.origin()

    p2 = Point(
        Length.from_meters(3),
        Length.from_meters(4),
    )

    assert p1.distance_to(p2).to_meters() == 5