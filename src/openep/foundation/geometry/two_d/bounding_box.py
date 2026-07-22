from __future__ import annotations

from dataclasses import dataclass

from openep.foundation.geometry.two_d.boundary import Boundary
from openep.foundation.base.value_object import ValueObject
from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.area import Area
from openep.foundation.units.length import Length


@dataclass(frozen=True, slots=True)
class BoundingBox(ValueObject, Boundary):
    """
    Immutable axis-aligned bounding box.
    """

    min_point: Point
    max_point: Point

    @property
    def width(self) -> Length:
        return self.max_point.x - self.min_point.x

    @property
    def height(self) -> Length:
        return self.max_point.y - self.min_point.y

    @property
    def area(self) -> Area:
        return self.width * self.height

    @property
    def center(self) -> Point:
        return Point(
            x=self.min_point.x + Length.from_millimeters(
                self.width.to_millimeters() // 2
            ),
            y=self.min_point.y + Length.from_millimeters(
                self.height.to_millimeters() // 2
            ),
        )

    def contains(self, point: Point) -> bool:
        return (
            self.min_point.x.to_millimeters()
            <= point.x.to_millimeters()
            <= self.max_point.x.to_millimeters()
            and
            self.min_point.y.to_millimeters()
            <= point.y.to_millimeters()
            <= self.max_point.y.to_millimeters()
        )

    def __str__(self) -> str:
        return (
            f"BoundingBox("
            f"{self.min_point} -> {self.max_point})"
        )