from __future__ import annotations

from openep.domain.electrical.protection.breaker import Breaker
from openep.domain.electrical.protection.standard_breakers import (
    b10,
    b13,
    b16,
    c20,
    c32_3p,
)


class BreakerSelector:
    """
    Selects a standard breaker based on required current
    and number of poles.
    """

    @staticmethod
    def select(
        current: float,
        poles: int = 1,
    ) -> Breaker:

        if poles == 3:
            if current <= 32:
                return c32_3p()

            raise ValueError(
                f"No 3-pole breaker available for {current} A."
            )

        if current <= 10:
            return b10()

        if current <= 13:
            return b13()

        if current <= 16:
            return b16()

        if current <= 20:
            return c20()

        raise ValueError(
            f"No breaker available for {current} A."
        )