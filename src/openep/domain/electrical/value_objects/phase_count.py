from enum import IntEnum


class PhaseCount(IntEnum):
    """
    Number of electrical phases.
    """

    SINGLE = 1
    TWO = 2
    THREE = 3

    def __str__(self) -> str:
        return str(int(self))