from enum import StrEnum


class CurrentType(StrEnum):
    """
    Type of electrical current.
    """

    AC = "AC"
    DC = "DC"