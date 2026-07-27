from __future__ import annotations

import math

from openep.domain.electrical.value_objects import (
    CrossSection,
    VoltageDrop,
)


class VoltageDropCalculator:
    """
    Calculates the voltage drop of an electrical circuit.

    The calculator returns both

    - absolute voltage drop [V]
    - relative voltage drop [%]

    Copper conductor is assumed unless another
    resistivity is supplied.
    """

    def calculate(
        self,
        *,
        operating_current: float,
        length_m: float,
        cross_section: CrossSection,
        nominal_voltage: float,
        phases: int = 1,
        resistivity: float = 0.0178,
    ) -> VoltageDrop:
        """
        Calculate voltage drop.

        Parameters
        ----------
        operating_current:
            Current in ampere.

        length_m:
            Cable length in meter.

        cross_section:
            Conductor cross section.

        nominal_voltage:
            System voltage.

        phases:
            1 or 3.

        resistivity:
            Ω·mm²/m
            Copper default = 0.0178
        """

        if operating_current < 0:
            raise ValueError(
                "Operating current must not be negative."
            )

        if length_m < 0:
            raise ValueError(
                "Cable length must not be negative."
            )

        if nominal_voltage <= 0:
            raise ValueError(
                "Nominal voltage must be greater than zero."
            )

        area = float(cross_section)

        if phases == 1:
            voltage = (
                2
                * length_m
                * operating_current
                * resistivity
            ) / area

        elif phases == 3:
            voltage = (
                math.sqrt(3)
                * length_m
                * operating_current
                * resistivity
            ) / area

        else:
            raise ValueError(
                "Only one- and three-phase systems are supported."
            )

        percent = (
            voltage
            / nominal_voltage
            * 100
        )

        return VoltageDrop(
            volts=voltage,
            percent=percent,
        )