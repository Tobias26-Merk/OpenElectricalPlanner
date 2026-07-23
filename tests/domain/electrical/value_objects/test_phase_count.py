from openep.domain.electrical.value_objects import PhaseCount


def test_single_phase():
    assert PhaseCount.SINGLE == 1


def test_two_phase():
    assert PhaseCount.TWO == 2


def test_three_phase():
    assert PhaseCount.THREE == 3


def test_string():
    assert str(PhaseCount.THREE) == "3"