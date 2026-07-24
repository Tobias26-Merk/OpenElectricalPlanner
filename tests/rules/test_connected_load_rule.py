from openep.rules import (
    ConnectedLoadRule,
    RuleContext,
)


class DummyCircuit:
    pass


class DummyCalculator:
    def connected_load(self, circuit):
        return 3520


def test_connected_load_rule(monkeypatch):
    rule = ConnectedLoadRule()

    monkeypatch.setattr(
        rule,
        "_calculator",
        DummyCalculator(),
    )

    context = RuleContext(DummyCircuit())

    rule.execute(context)

    assert context.get("connected_load") == 3520