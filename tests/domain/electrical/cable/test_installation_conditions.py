from openep.domain.electrical.cable.installation_conditions import (
    InstallationConditions,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)


def test_defaults():
    conditions = InstallationConditions(
        method=InstallationMethod.C
    )

    assert conditions.method == InstallationMethod.C
    assert conditions.ambient_temperature == 30
    assert conditions.grouped_circuits == 1
    assert conditions.length_m == 0
    assert conditions.max_voltage_drop_percent == 3


def test_custom_values():
    conditions = InstallationConditions(
        method=InstallationMethod.B2,
        ambient_temperature=40,
        grouped_circuits=4,
        length_m=55,
        max_voltage_drop_percent=5,
    )

    assert conditions.method == InstallationMethod.B2
    assert conditions.ambient_temperature == 40
    assert conditions.grouped_circuits == 4
    assert conditions.length_m == 55
    assert conditions.max_voltage_drop_percent == 5