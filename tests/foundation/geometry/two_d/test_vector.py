from openep.foundation.geometry.two_d.point import Point
from openep.foundation.geometry.two_d.vector import Vector
from openep.foundation.units.length import Length


def test_zero_vector():
    vector = Vector.zero()

    assert vector.length.to_millimeters() == 0


def test_vector_length():
    vector = Vector(
        Length.from_meters(3),
        Length.from_meters(4),
    )

    assert vector.length.to_meters() == 5


def test_vector_angle():
    vector = Vector(
        Length.from_meters(1),
        Length.from_meters(0),
    )

    assert vector.angle == 0


def test_vector_addition():
    a = Vector(
        Length.from_meters(1),
        Length.from_meters(2),
    )

    b = Vector(
        Length.from_meters(3),
        Length.from_meters(1),
    )

    c = a + b

    assert c.dx.to_meters() == 4
    assert c.dy.to_meters() == 3


def test_point_vector():
    p1 = Point.origin()

    p2 = Point(
        Length.from_meters(3),
        Length.from_meters(4),
    )

    vector = p1.vector_to(p2)

    assert vector.length.to_meters() == 5


def test_move_point():
    point = Point.origin()

    moved = point.move(
        Vector(
            Length.from_meters(2),
            Length.from_meters(1),
        )
    )

    assert moved.x.to_meters() == 2
    assert moved.y.to_meters() == 1