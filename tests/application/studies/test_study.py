import pytest

from openep.application.studies import Study
from openep.domain.electrical.network import ElectricalNetwork


class DummyStudy(Study):

    def calculate(self):
        return "OK"


def test_create_study():

    network = ElectricalNetwork()

    study = DummyStudy(network)

    assert study.network is network


def test_default_name():

    network = ElectricalNetwork()

    study = DummyStudy(network)

    assert study.name == "DummyStudy"


def test_custom_name():

    network = ElectricalNetwork()

    study = DummyStudy(
        network,
        name="Voltage Drop",
    )

    assert study.name == "Voltage Drop"


def test_calculate():

    network = ElectricalNetwork()

    study = DummyStudy(network)

    assert study.calculate() == "OK"


def test_study_is_abstract():

    network = ElectricalNetwork()

    with pytest.raises(TypeError):
        Study(network)