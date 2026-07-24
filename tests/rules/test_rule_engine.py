from openep.rules import (
    Rule,
    RuleContext,
    RuleEngine,
)


class DummyCircuit:
    pass


class DummyRule(Rule):
    def execute(self, context: RuleContext) -> None:
        context.set("answer", 42)


def test_engine():
    engine = RuleEngine()

    engine.add_rule(DummyRule())

    result = engine.calculate(
        RuleContext(DummyCircuit())
    )

    assert result.values["answer"] == 42