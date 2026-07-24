from openep.domain.electrical.cable.current_capacity_table import (
    CurrentCapacityTable,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)


def test_table_exists():

    table = CurrentCapacityTable.get(
        InstallationMethod.C
    )

    assert len(table) > 0


def test_first_entry():

    table = CurrentCapacityTable.get(
        InstallationMethod.C
    )

    assert table[0].cross_section == 1.5
    assert table[0].current == 18.5