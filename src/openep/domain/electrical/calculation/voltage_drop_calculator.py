from __future__ import annotations

from openep.domain.electrical.calculation.voltage_drop import VoltageDrop


class VoltageDropCalculator:
    """
    Calculates the voltage drop for copper conductors.

    Initial implementation:

    - Single-phase AC
    - Copper conductors
    - cos(phi) = 1

    Future versions can extend this implementation with:

    - Three-phase AC
    - Aluminium conductors
    - Temperature correction
    - Reactance
    - cos(phi)
    - DIN VDE 0100-520
    """

    COPPER_RESISTIVITY = 0.0175  # Ω·mm²/m

    @classmethod
    def calculate(
        cls,
        *,
        current: float,
        length_m: float,
        cross_section_mm2: float,
        nominal_voltage: float = 230.0,
    ) -> VoltageDrop:
        """
        Calculates the voltage drop.

        Formula:

            ΔU = (2 × L × I × ρ) / A

        Returns
        -------
        VoltageDrop
            Voltage drop value object containing volts and percent.
        """

        if current < 0:
            raise ValueError(
                "Current must not be negative."
            )

        if length_m < 0:
            raise ValueError(
                "Length must not be negative."
            )

        if cross_section_mm2 <= 0:
            raise ValueError(
                "Cross-section must be greater than zero."
            )

        if nominal_voltage <= 0:
            raise ValueError(
                "Nominal voltage must be greater than zero."
            )

        volts = (
            2
            * length_m
            * current
            * cls.COPPER_RESISTIVITY
            / cross_section_mm2
        )

        percent = volts / nominal_voltage * 100

        return VoltageDrop(
            volts=volts,
            percent=percent,
        )

    @classmethod
    def voltage_drop(
        cls,
        *,
        current: float,
        length_m: float,
        cross_section_mm2: float,
    ) -> float:
        """
        Backwards compatible helper.

        Returns only the voltage drop in volts.
        """

        return cls.calculate(
            current=current,
            length_m=length_m,
            cross_section_mm2=cross_section_mm2,
        ).volts

    @classmethod
    def voltage_drop_percent(
        cls,
        *,
        current: float,
        length_m: float,
        cross_section_mm2: float,
        nominal_voltage: float = 230.0,
    ) -> float:
        """
        Backwards compatible helper.

        Returns only the voltage drop percentage.
        """

        return cls.calculate(
            current=current,
            length_m=length_m,
            cross_section_mm2=cross_section_mm2,
            nominal_voltage=nominal_voltage,
        ).percent