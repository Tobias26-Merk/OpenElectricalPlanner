from __future__ import annotations

from openep.domain.electrical.cable.cable_factory import CableFactory
from openep.domain.electrical.cable.cable_sizing_service import (
    CableSizingService,
)
from openep.foundation.units.length import Length

from .context import RuleContext
from .rule import Rule


class CableRule(Rule):
    """
    Selects and creates the cable for a circuit.

    Requires:
        OperatingCurrentRule

    Uses:
        CableSizingService
        CableFactory
    """

    def execute(self, context: RuleContext) -> None:
        operating_current = context.result.operating_current

        # Backwards compatibility
        if operating_current is None:
            operating_current = context.get("operating_current")

        if operating_current is None:
            raise ValueError(
                "OperatingCurrentRule must run before CableRule."
            )

        conditions = context.design.installation

        cross_section = CableSizingService.select_cross_section(
            current=operating_current,
            conditions=conditions,
        )

        cable = CableFactory.create(
            cross_section=cross_section,
            length=Length.from_meters(conditions.length_m),
            installation_method=conditions.method,
            material=conditions.material,
        )

        context.result.cable = cable
        context.set("cable", cable)