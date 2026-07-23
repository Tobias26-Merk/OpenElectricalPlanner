from openep.domain.electrical.value_objects import CurrentType


def test_current_type_values():
    assert CurrentType.AC == "AC"
    assert CurrentType.DC == "DC"


def test_current_type_string():
    assert str(CurrentType.AC) == "AC"
    assert str(CurrentType.DC) == "DC"