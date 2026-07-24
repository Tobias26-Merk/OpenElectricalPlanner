from openep.rules import (
    OperatingCurrentRule,
    RuleContext,
)


class DummyCircuit:
    pass


class DummyCalculator:
    def operating_current(self, power):
        return 15.3


def test_operating_current_rule(monkeypatch):
    rule = OperatingCurrentRule()

    monkeypatch.setattr(
        rule,
        "_calculator",
        DummyCalculator(),
    )

    context = RuleContext(DummyCircuit())
    context.set("connected_load", 3520)

    rule.execute(context)

    assert context.get("operating_current") == 15.3