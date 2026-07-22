import pytest

from openep.foundation.geometry.two_d.boundary import Boundary
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.area import Area
from openep.foundation.units.length import Length


class DummyBoundary(Boundary):
    @property
    def area(self) -> Area:
        return Area.from_square_meters(20)

    @property
    def width(self) -> Length:
        return Length.from_meters(5)

    @property
    def height(self) -> Length:
        return Length.from_meters(4)

    @property
    def center(self) -> Point:
        return Point(
            Length.from_meters(2.5),
            Length.from_meters(2),
        )

    def contains(self, point: Point) -> bool:
        return True


def test_boundary_area():
    boundary = DummyBoundary()

    assert boundary.area.to_square_meters() == 20


def test_boundary_width():
    boundary = DummyBoundary()

    assert boundary.width.to_meters() == 5


def test_boundary_height():
    boundary = DummyBoundary()

    assert boundary.height.to_meters() == 4


def test_boundary_center():
    boundary = DummyBoundary()

    assert boundary.center.x.to_meters() == 2.5
    assert boundary.center.y.to_meters() == 2


def test_boundary_contains():
    boundary = DummyBoundary()

    point = Point.origin()

    assert boundary.contains(point)