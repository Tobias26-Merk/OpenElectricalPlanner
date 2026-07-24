from openep.domain.electrical.cable.cable_selector import CableSelector
from openep.domain.electrical.cable.installation_conditions import (
    InstallationConditions,
)
from openep.domain.electrical.cable.installation_method import (
    InstallationMethod,
)


def default_conditions():
    return InstallationConditions(
        method=InstallationMethod.C
    )


def test_16a():
    assert (
        CableSelector.select_cross_section(
            16,
            default_conditions(),
        )
        == 1.5
    )


def test_20a():
    assert (
        CableSelector.select_cross_section(
            20,
            default_conditions(),
        )
        == 2.5
    )


def test_25a():
    assert (
        CableSelector.select_cross_section(
            25,
            default_conditions(),
        )
        == 4.0
    )


def test_32a():
    assert (
        CableSelector.select_cross_section(
            32,
            default_conditions(),
        )
        == 6.0
    )


def test_63a():
    assert (
        CableSelector.select_cross_section(
            63,
            default_conditions(),
        )
        == 16.0
    )


def test_exact_limit_18_5a():
    assert (
        CableSelector.select_cross_section(
            18.5,
            default_conditions(),
        )
        == 2.5
    )


def test_exact_limit_24a():
    assert (
        CableSelector.select_cross_section(
            24,
            default_conditions(),
        )
        == 4.0
    )


def test_exact_limit_41a():
    assert (
        CableSelector.select_cross_section(
            41,
            default_conditions(),
        )
        == 10.0
    )


def test_over_maximum():
    import pytest

    with pytest.raises(ValueError):
        CableSelector.select_cross_section(
            100,
            default_conditions(),
        )