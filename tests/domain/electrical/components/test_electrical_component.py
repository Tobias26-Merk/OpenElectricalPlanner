from openep.domain.electrical.components import (
    ElectricalComponent,
)


def test_component_has_uuid():
    component = ElectricalComponent()

    assert component.id is not None


def test_component_name():
    component = ElectricalComponent(
        name="Motor M1",
    )

    assert component.name == "Motor M1"


def test_component_metadata():
    component = ElectricalComponent()

    component.metadata["manufacturer"] = "ABB"

    assert component.metadata["manufacturer"] == "ABB"