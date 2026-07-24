from __future__ import annotations


class VoltageDropCalculator:
    """
    Calculates the voltage drop for copper conductors.

    Initial implementation:
    - Single-phase AC
    - Copper conductors
    - cos(phi) = 1
    """

    COPPER_RESISTIVITY = 0.0175  # Ω·mm²/m

    @classmethod
    def voltage_drop(
        cls,
        current: float,
        length_m: float,
        cross_section_mm2: float,
    ) -> float:
        """
        Returns voltage drop in volts.

        Formula:

        ΔU = (2 × L × I × ρ) / A
        """

        if current < 0:
            raise ValueError("Current must not be negative.")

        if length_m < 0:
            raise ValueError("Length must not be negative.")

        if cross_section_mm2 <= 0:
            raise ValueError("Cross-section must be greater than zero.")

        return (
            2
            * length_m
            * current
            * cls.COPPER_RESISTIVITY
            / cross_section_mm2
        )

    @classmethod
    def voltage_drop_percent(
        cls,
        current: float,
        length_m: float,
        cross_section_mm2: float,
        nominal_voltage: float = 230.0,
    ) -> float:

        drop = cls.voltage_drop(
            current=current,
            length_m=length_m,
            cross_section_mm2=cross_section_mm2,
        )

        return drop / nominal_voltage * 100