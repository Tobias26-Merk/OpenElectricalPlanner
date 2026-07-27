from openep.domain.electrical.cable.cable_factory import CableFactory
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)
from openep.foundation.units.length import Length


def test_create_default_cable():
    cable = CableFactory.create(
        2.5,
        length=Length.from_meters(25),
        installation_method=InstallationMethod.C,
    )

    assert cable.designation == "NYM 3x2.5 mm²"
    assert cable.length.to_meters() == 25
    assert cable.installation_method == InstallationMethod.C