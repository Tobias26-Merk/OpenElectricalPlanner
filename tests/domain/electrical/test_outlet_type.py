from openep.domain.electrical import OutletType


def test_outlet_type_values():
    assert OutletType.SCHUKO == "Schuko"

    assert OutletType.CEE_16_3P == "CEE 16A 3P"
    assert OutletType.CEE_32_3P == "CEE 32A 3P"
    assert OutletType.CEE_63_3P == "CEE 63A 3P"

    assert OutletType.USB_A == "USB-A"
    assert OutletType.USB_C == "USB-C"


def test_outlet_type_string():
    assert str(OutletType.SCHUKO) == "Schuko"