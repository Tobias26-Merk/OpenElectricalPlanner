from openep.rules import (
    OperatingCurrentRule,
    RuleContext,
)


class DummyCircuit:
    pass


class DummyCalculator:
    def operating_current(
        self,
        power_watts,
        voltage=230.0,
        power_factor=1.0,
    ):
        assert power_watts == 3520
        assert voltage == 230.0
        assert power_factor == 1.0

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

    assert context.result.operating_current == 15.3
    assert context.get("operating_current") == 15.3