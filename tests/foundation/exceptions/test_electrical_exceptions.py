from openep.foundation.exceptions.electrical import (
    DeviceOutsideRoomException,
    ElectricalException,
    EmptyDeviceNameException,
)


def test_electrical_exception_inheritance():
    assert issubclass(ElectricalException, Exception)


def test_empty_device_name_exception():
    exception = EmptyDeviceNameException()

    assert isinstance(exception, ElectricalException)


def test_device_outside_room_exception():
    exception = DeviceOutsideRoomException()

    assert isinstance(exception, ElectricalException)