from __future__ import annotations

from openep.domain.electrical.short_circuit.initial_short_circuit_current_calculator import (
    InitialShortCircuitCurrentCalculator,
)
from openep.domain.electrical.short_circuit.thevenin_equivalent_calculator import (
    TheveninEquivalentCalculator,
)
from openep.domain.electrical.source import SupplySource
from openep.standards.iec60909 import (
    ShortCircuitCase,
    VoltageFactor,
)

from .short_circuit_network import ShortCircuitNetwork
from .short_circuit_result import ShortCircuitResult


class ShortCircuitCalculator:
    """
    IEC 60909 short-circuit calculator.

    During the migration phase both APIs are supported:

    - SupplySource (legacy)
    - ShortCircuitNetwork (new)

    If no IEC 60909 calculation case is specified,
    the previous behaviour is preserved.
    """

    @staticmethod
    def calculate(
        source: SupplySource | ShortCircuitNetwork,
        *,
        case: ShortCircuitCase | None = None,
    ) -> ShortCircuitResult:
        """
        Legacy API.

        Calculates the short-circuit result from either a SupplySource
        or a ShortCircuitNetwork.
        """
        if isinstance(source, ShortCircuitNetwork):
            nominal_voltage = source.nominal_voltage
            impedance = source.impedance
            ik = source.short_circuit_current
        else:
            nominal_voltage = source.nominal_voltage
            impedance = source.source_impedance
            ik = source.short_circuit_current

        # Optional IEC 60909 voltage factor
        if case is not None:
            factor = VoltageFactor.value(case)
            ik *= factor

        return ShortCircuitResult(
            ik=ik,
            source_impedance=impedance,
            nominal_voltage=nominal_voltage,
        )

    @staticmethod
    def calculate_network(
        *,
        network,
        from_node,
        to_node,
        nominal_voltage: float,
    ) -> float:
        """
        Calculates the initial symmetrical short-circuit current
        from an electrical network.

        This is the new API used by the evolving IEC 60909 domain model.
        """
        equivalent = TheveninEquivalentCalculator.calculate(
            network,
            from_node,
            to_node,
        )

        return InitialShortCircuitCurrentCalculator.calculate(
            nominal_voltage=nominal_voltage,
            equivalent=equivalent,
        )