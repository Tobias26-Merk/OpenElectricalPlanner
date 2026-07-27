from __future__ import annotations

from openep.domain.electrical.cable.conductor_data import (
    ConductorDatabase,
)
from openep.domain.electrical.cable.conductor_material import (
    ConductorMaterial,
)
from openep.domain.electrical.value_objects.impedance import (
    Impedance,
)
from openep.domain.electrical.value_objects.reactance import (
    Reactance,
)
from openep.domain.electrical.value_objects.resistance import (
    Resistance,
)

from .cable_impedance import CableImpedance


class CableImpedanceCalculator:
    """
    Calculates the electrical impedance of a conductor.

    Currently only the resistive component is considered.
    The API already supports future extensions for AC reactance.
    """

    @staticmethod
    def resistance(
        *,
        length_m: float,
        cross_section_mm2: float,
        material: ConductorMaterial,
    ) -> CableImpedance:
        """
        Calculates the conductor impedance at 20 °C.

        Parameters
        ----------
        length_m:
            Conductor length in metres.

        cross_section_mm2:
            Conductor cross section in mm².

        material:
            Conductor material.

        Returns
        -------
        CableImpedance
        """

        if length_m < 0:
            raise ValueError("Length must be >= 0.")

        if cross_section_mm2 <= 0:
            raise ValueError(
                "Cross section must be > 0."
            )

        rho = ConductorDatabase.properties(
            material
        ).resistivity

        resistance = (
            rho
            * length_m
            / cross_section_mm2
        )

        return CableImpedance(
            resistance=resistance,
            reactance=0.0,
        )

    @staticmethod
    def impedance(
        *,
        length_m: float,
        cross_section_mm2: float,
        material: ConductorMaterial,
    ) -> Impedance:
        """
        Calculates the conductor impedance as a domain value object.
        """

        cable_impedance = CableImpedanceCalculator.resistance(
            length_m=length_m,
            cross_section_mm2=cross_section_mm2,
            material=material,
        )

        return Impedance(
            resistance=Resistance(
                cable_impedance.resistance
            ),
            reactance=Reactance(
                cable_impedance.reactance
            ),
        )