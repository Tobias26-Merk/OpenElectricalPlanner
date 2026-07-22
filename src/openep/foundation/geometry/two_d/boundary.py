from __future__ import annotations

from abc import ABC, abstractmethod

from openep.foundation.geometry.two_d.point import Point
from openep.foundation.units.area import Area
from openep.foundation.units.length import Length


class Boundary(ABC):
    """
    Abstract base class for all room boundaries.
    """

    @property
    @abstractmethod
    def area(self) -> Area:
        pass

    @property
    @abstractmethod
    def width(self) -> Length:
        pass

    @property
    @abstractmethod
    def height(self) -> Length:
        pass

    @property
    @abstractmethod
    def center(self) -> Point:
        pass

    @abstractmethod
    def contains(self, point: Point) -> bool:
        pass