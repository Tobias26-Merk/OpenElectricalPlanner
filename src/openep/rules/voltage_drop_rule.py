from __future__ import annotations

from openep.domain.electrical.calculation.voltage_drop_calculator import (
    VoltageDropCalculator,
)

from .context import RuleContext
from .rule import Rule


class VoltageDropRule(Rule):
    """
    Calculates the voltage drop of the selected cable.

    Requires:
        CableRule
    """

    MAX_VOLTAGE_DROP_PERCENT = 3.0

    def execute(self, context: RuleContext) -> None:
        cable = context.result.cable

        if cable is None:
            cable = context.get("cable")

        if cable is None:
            raise ValueError(
                "CableRule must run before VoltageDropRule."
            )

        current = context.result.operating_current

        if current is None:
            current = context.get("operating_current")

        if current is None:
            raise ValueError(
                "OperatingCurrentRule must run before VoltageDropRule."
            )

        voltage_drop = VoltageDropCalculator.calculate(
            current=current,
            length_m=cable.length.to_meters(),
            cross_section_mm2=cable.cross_section,
            nominal_voltage=context.design.nominal_voltage,
        )

        context.result.voltage_drop = voltage_drop

        context.set(
            "voltage_drop",
            voltage_drop,
        )

        if (
            voltage_drop.percent
            > self.MAX_VOLTAGE_DROP_PERCENT
        ):
            context.result.add_message(
                "Voltage drop exceeds the recommended "
                f"maximum ({voltage_drop.percent:.2f} %)."
            )