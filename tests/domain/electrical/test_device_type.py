from openep.domain.electrical.device_type import DeviceType


def test_device_type_values():
    assert DeviceType.OUTLET.value == "outlet"
    assert DeviceType.SWITCH.value == "switch"
    assert DeviceType.LIGHT.value == "light"
    assert DeviceType.SMOKE_DETECTOR.value == "smoke_detector"
    assert DeviceType.DATA_OUTLET.value == "data_outlet"
    assert DeviceType.TV_OUTLET.value == "tv_outlet"
    assert DeviceType.EV_CHARGER.value == "ev_charger"


def test_device_type_is_string_enum():
    assert str(DeviceType.OUTLET) == "outlet"