from __future__ import annotations

from openep.application import EngineeringPipeline
from openep.rules import (
    BreakerRule,
    CableRule,
    ConnectedLoadRule,
    OperatingCurrentRule,
    RuleEngine,
    VoltageDropRule,
)


def test_default_pipeline_can_be_created() -> None:
    pipeline = EngineeringPipeline.default()

    assert pipeline is not None


def test_pipeline_has_calculate_method() -> None:
    pipeline = EngineeringPipeline.default()

    assert callable(pipeline.calculate)


def test_default_pipeline_contains_voltage_drop_rule() -> None:
    pipeline = EngineeringPipeline.default()

    engine = pipeline._engine

    assert any(
        isinstance(rule, VoltageDropRule)
        for rule in engine.rules
    )


def test_default_pipeline_rule_order() -> None:
    pipeline = EngineeringPipeline.default()

    names = [
        type(rule).__name__
        for rule in pipeline._engine.rules
    ]

    assert names == [
        "ConnectedLoadRule",
        "OperatingCurrentRule",
        "BreakerRule",
        "CableRule",
        "VoltageDropRule",
        "ValidationRule",
    ]


def test_rule_engine_accepts_voltage_drop_rule() -> None:
    engine = RuleEngine(
        ConnectedLoadRule(),
        OperatingCurrentRule(),
        BreakerRule(),
        CableRule(),
        VoltageDropRule(),
    )

    assert len(engine.rules) == 5