from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ValueObject:
    """
    Base class for immutable value objects.

    Equality is based solely on the contained values.
    """

    pass