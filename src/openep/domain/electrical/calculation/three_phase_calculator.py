from __future__ import annotations

import math


class ThreePhaseCalculator:
    """
    Electrical engineering formulas for AC systems.
    """

    @staticmethod
    def single_phase_current(
        power_w: float,
        voltage_v: float = 230.0,
        power_factor: float = 1.0,
    ) -> float:
        """
        I = P / (U × cosφ)
        """

        if power_w < 0:
            raise ValueError("Power must be >= 0.")

        if voltage_v <= 0:
            raise ValueError("Voltage must be > 0.")

        if not 0 < power_factor <= 1:
            raise ValueError(
                "Power factor must be within (0,1]."
            )

        return power_w / (voltage_v * power_factor)

    @staticmethod
    def three_phase_current(
        power_w: float,
        voltage_v: float = 400.0,
        power_factor: float = 1.0,
    ) -> float:
        """
        I = P / (√3 × U × cosφ)
        """

        if power_w < 0:
            raise ValueError("Power must be >= 0.")

        if voltage_v <= 0:
            raise ValueError("Voltage must be > 0.")

        if not 0 < power_factor <= 1:
            raise ValueError(
                "Power factor must be within (0,1]."
            )

        return power_w / (
            math.sqrt(3)
            * voltage_v
            * power_factor
        )

    @staticmethod
    def apparent_power(
        current_a: float,
        voltage_v: float,
        phases: int = 3,
    ) -> float:
        """
        Returns apparent power in VA.
        """

        if current_a < 0:
            raise ValueError("Current must be >= 0.")

        if voltage_v <= 0:
            raise ValueError("Voltage must be > 0.")

        if phases == 1:
            return current_a * voltage_v

        if phases == 3:
            return (
                math.sqrt(3)
                * voltage_v
                * current_a
            )

        raise ValueError(
            "Only 1 or 3 phases supported."
        )