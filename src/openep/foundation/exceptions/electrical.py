from openep.foundation.exceptions.domain_exception import DomainException


class ElectricalException(DomainException):
    """Base exception for the electrical domain."""


class EmptyDeviceNameException(ElectricalException):
    """Device name must not be empty."""


class DeviceOutsideRoomException(ElectricalException):
    """Device must be located inside its room."""


class InvalidMountingHeightException(ElectricalException):
    """Mounting height is invalid."""


class InvalidRotationException(ElectricalException):
    """Rotation must be between 0 and 360 degrees."""