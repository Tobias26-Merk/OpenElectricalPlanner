from openep.domain.electrical.cable.cable_sizing_service import (
    CableSizingService,
)
from openep.domain.electrical.cable.installation_conditions import (
    InstallationConditions,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)


def default_conditions(length):

    return InstallationConditions(
        method=InstallationMethod.C,
        length_m=length,
        max_voltage_drop_percent=3,
    )


def test_short_cable():

    cable = CableSizingService.select_cross_section(
        current=16,
        conditions=default_conditions(10),
    )

    assert cable == 1.5


def test_long_cable():

    cable = CableSizingService.select_cross_section(
        current=16,
        conditions=default_conditions(100),
    )

    assert cable > 1.5


def test_32a():

    cable = CableSizingService.select_cross_section(
        current=32,
        conditions=default_conditions(25),
    )

    assert cable == 6.0