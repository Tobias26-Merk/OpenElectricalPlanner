from openep.domain.electrical.circuit import Circuit
from openep.domain.electrical.cable.cable import Cable
from openep.domain.electrical.cable.cable_type import CableType
from openep.domain.electrical.cable.conductor_material import (
    ConductorMaterial,
)
from openep.domain.electrical.cable.insulation_type import (
    InsulationType,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)
from openep.domain.electrical.protection import (
    Breaker,
    BreakerCharacteristic,
    PoleCount,
)
from openep.domain.electrical.value_objects import Current
from openep.foundation.identifiers.entity_id import EntityId
from openep.foundation.units.length import Length


def test_assign_breaker():
    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    breaker = Breaker(
        id=EntityId.new(),
        name="LS1",
        rated_current=Current.from_amperes(16),
        characteristic=BreakerCharacteristic.B,
        poles=PoleCount.ONE,
    )

    circuit.assign_breaker(breaker)

    assert circuit.breaker == breaker
    assert circuit.has_breaker


def test_assign_cable():
    circuit = Circuit(
        id=EntityId.new(),
        name="F1",
    )

    cable = Cable(
        id=EntityId.new(),
        designation="NYM-J",
        cross_section=2.5,
        length=Length.from_meters(25),
        type=CableType.NYM,
        material=ConductorMaterial.COPPER,
        insulation=InsulationType.PVC,
        installation_method=InstallationMethod.B2,
    )

    circuit.assign_cable(cable)

    assert circuit.cable == cable
    assert circuit.has_cable