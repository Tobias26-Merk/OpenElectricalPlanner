from __future__ import annotations

import math


class PowerCalculator:
    """
    Calculates active, apparent and reactive power.
    """

    @staticmethod
    def active_power(
        apparent_power_va: float,
        power_factor: float,
    ) -> float:
        """
        P = S × cosφ
        """

        if apparent_power_va < 0:
            raise ValueError("Apparent power must be >= 0.")

        if not 0 <= power_factor <= 1:
            raise ValueError(
                "Power factor must be between 0 and 1."
            )

        return apparent_power_va * power_factor

    @staticmethod
    def apparent_power(
        active_power_w: float,
        power_factor: float,
    ) -> float:
        """
        S = P / cosφ
        """

        if active_power_w < 0:
            raise ValueError("Active power must be >= 0.")

        if not 0 < power_factor <= 1:
            raise ValueError(
                "Power factor must be within (0,1]."
            )

        return active_power_w / power_factor

    @staticmethod
    def reactive_power(
        active_power_w: float,
        power_factor: float,
    ) -> float:
        """
        Q = P × tan(arccos(cosφ))
        """

        if active_power_w < 0:
            raise ValueError("Active power must be >= 0.")

        if not 0 < power_factor <= 1:
            raise ValueError(
                "Power factor must be within (0,1]."
            )

        phi = math.acos(power_factor)

        return active_power_w * math.tan(phi)