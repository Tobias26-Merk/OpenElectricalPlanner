from openep.domain.electrical.cable.conductor_material import (
    ConductorMaterial,
)
from openep.domain.electrical.cable.current_capacity_table import (
    CurrentCapacityTable,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)


def test_table_exists():

    table = CurrentCapacityTable.get(
        InstallationMethod.C,
        ConductorMaterial.COPPER,
    )

    assert len(table) > 0


def test_first_entry():

    table = CurrentCapacityTable.get(
        InstallationMethod.C,
        ConductorMaterial.COPPER,
    )

    first = table[0]

    assert first.cross_section == 1.5

    assert first.current == 18.5

    assert first.material == ConductorMaterial.COPPER