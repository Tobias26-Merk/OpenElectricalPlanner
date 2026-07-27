from __future__ import annotations

from openep.rules import (
    BreakerRule,
    CableRule,
    ConnectedLoadRule,
    OperatingCurrentRule,
    RuleEngine,
    ValidationRule,
    VoltageDropRule,
)


class EngineeringPipeline:
    """
    Public application service for electrical engineering calculations.

    The pipeline encapsulates the complete engineering workflow and
    exposes a stable API to applications.

    Example
    -------
    >>> pipeline = EngineeringPipeline.default()
    >>> result = pipeline.calculate(circuit)
    """

    def __init__(self, engine: RuleEngine) -> None:
        self._engine = engine

    @classmethod
    def default(cls) -> "EngineeringPipeline":
        """
        Creates the default engineering pipeline.
        """

        engine = RuleEngine(
            ConnectedLoadRule(),
            OperatingCurrentRule(),
            BreakerRule(),
            CableRule(),
            VoltageDropRule(),
            ValidationRule(),
        )

        return cls(engine)

    def calculate(self, circuit: object):
        """
        Executes the engineering pipeline.
        """

        return self._engine.calculate(circuit)