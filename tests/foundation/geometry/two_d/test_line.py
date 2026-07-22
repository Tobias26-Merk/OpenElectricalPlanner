from openep.foundation.geometry.two_d.line import Line
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.length import Length


def test_line_length():
    line = Line(
        Point.origin(),
        Point(
            Length.from_meters(3),
            Length.from_meters(4),
        ),
    )

    assert line.length.to_meters() == 5


def test_midpoint():
    line = Line(
        Point.origin(),
        Point(
            Length.from_meters(4),
            Length.from_meters(2),
        ),
    )

    midpoint = line.midpoint

    assert midpoint.x.to_meters() == 2
    assert midpoint.y.to_meters() == 1


def test_direction():
    line = Line(
        Point.origin(),
        Point(
            Length.from_meters(0),
            Length.from_meters(5),
        ),
    )

    assert round(line.direction.angle) == 90