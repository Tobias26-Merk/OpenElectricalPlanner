from __future__ import annotations

from openep.domain.electrical.calculation.voltage_drop import VoltageDrop
from openep.rules import RuleContext, RuleResult, ValidationRule


class DummyCircuit:
    pass


def create_context() -> RuleContext:
    return RuleContext(
        circuit=DummyCircuit(),
        result=RuleResult(),
    )


def test_validation_passes_without_voltage_drop() -> None:
    context = create_context()

    ValidationRule().execute(context)

    assert "Voltage drop not calculated." in context.result.messages


def test_validation_detects_large_voltage_drop() -> None:
    context = create_context()

    context.result.voltage_drop = VoltageDrop(
        volts=9.5,
        percent=4.2,
    )

    ValidationRule().execute(context)

    assert any(
        "Voltage drop exceeds" in message
        for message in context.result.messages
    )


def test_validation_accepts_small_voltage_drop() -> None:
    context = create_context()

    context.result.voltage_drop = VoltageDrop(
        volts=2.3,
        percent=1.0,
    )

    ValidationRule().execute(context)

    assert not any(
        "Voltage drop exceeds" in message
        for message in context.result.messages
    )