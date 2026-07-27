from openep.domain.electrical.cable import ElectricalCable


def test_default_cable():

    cable = ElectricalCable()

    assert cable.length == 0.0


def test_default_material():

    cable = ElectricalCable()

    assert cable.material == "Cu"


def test_unsized():

    cable = ElectricalCable()

    assert not cable.is_sized()


def test_sized():

    cable = ElectricalCable(
        cross_section=16.0,
    )

    assert cable.is_sized()


def test_length():

    cable = ElectricalCable(
        length=25.0,
    )

    assert cable.length == 25.0