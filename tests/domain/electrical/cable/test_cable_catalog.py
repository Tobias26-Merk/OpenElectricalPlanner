from openep.domain.electrical.cable.cable_catalog import (
    CableCatalog,
)


def test_nym():

    assert CableCatalog.NYM_J.designation == "NYM-J"

    assert CableCatalog.NYM_J.material == "Cu"


def test_nyy():

    assert CableCatalog.NYY_J.designation == "NYY-J"


def test_h07rn():

    assert CableCatalog.H07RN_F.designation == "H07RN-F"