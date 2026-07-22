from openep.foundation.exceptions.domain_exception import DomainException


class BuildingException(DomainException):
    """Base exception for the building domain."""


class EmptyBuildingNameException(BuildingException):
    """Building name must not be empty."""


class DuplicateFloorException(BuildingException):
    """A floor with this number already exists."""


class FloorNotFoundException(BuildingException):
    """Floor does not exist."""


class EmptyFloorNameException(BuildingException):
    """Floor name must not be empty."""


class DuplicateRoomException(BuildingException):
    """Room already exists on this floor."""


class RoomNotFoundException(BuildingException):
    """Room does not exist."""


class EmptyRoomNameException(BuildingException):
    """Room name must not be empty."""