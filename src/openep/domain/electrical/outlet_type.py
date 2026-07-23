from enum import StrEnum


class OutletType(StrEnum):
    """
    Standard outlet types.
    """

    SCHUKO = "Schuko"

    CEE_16_3P = "CEE 16A 3P"
    CEE_32_3P = "CEE 32A 3P"
    CEE_63_3P = "CEE 63A 3P"

    CEE_16_5P = "CEE 16A 5P"
    CEE_32_5P = "CEE 32A 5P"
    CEE_63_5P = "CEE 63A 5P"

    USB_A = "USB-A"
    USB_C = "USB-C"