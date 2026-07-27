from openep.rules.context import RuleContext


def test_rule_context_has_default_design_context():
    context = RuleContext(circuit=object())

    assert context.design.nominal_voltage == 230.0
    assert context.design.frequency == 50.0
    assert context.design.phases == 1
    assert context.design.installation.method.value == "C"