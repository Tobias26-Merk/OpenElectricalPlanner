from openep.rules import (
    BreakerRule,
    RuleContext,
)


class DummyCircuit:
    pass


def test_breaker_rule():
    context = RuleContext(DummyCircuit())

    context.result.operating_current = 15.3

    rule = BreakerRule()

    rule.execute(context)

    breaker = context.result.breaker

    assert breaker is not None
    assert breaker.name == "B16"
    assert breaker.rated_current.amperes == 16
    assert breaker.characteristic.value == "B"

    # backwards compatibility
    assert context.get("breaker") is breaker