from openep.rules import (
    Rule,
    RuleContext,
    RuleEngine,
)


class DummyCircuit:
    pass


class DummyRule(Rule):

    def execute(self, context: RuleContext) -> None:
        context.result.connected_load = 3520

        context.set(
            "connected_load",
            3520,
        )


def test_engine():

    result = (
        RuleEngine()
        .add(DummyRule())
        .calculate(DummyCircuit())
    )

    assert result.connected_load == 3520
    assert result.get("connected_load") == 3520