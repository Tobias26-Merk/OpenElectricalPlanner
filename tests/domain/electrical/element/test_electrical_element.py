import pytest

from openep.domain.electrical.element import ElectricalElement


class DummyElement(ElectricalElement):

    @property
    def nominal_voltage(self):
        return 400

    @property
    def impedance(self):
        return object()


def test_can_derive():
    DummyElement()


def test_is_abstract():

    with pytest.raises(TypeError):

        ElectricalElement()