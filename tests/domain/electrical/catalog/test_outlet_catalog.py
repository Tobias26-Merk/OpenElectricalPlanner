from openep.domain.electrical.catalog import OutletCatalog


def test_schuko_rating():
    rating = OutletCatalog.schuko()

    assert rating.voltage.volts == 230
    assert rating.current.amperes == 16


def test_cee16_rating():
    rating = OutletCatalog.cee16_5p()

    assert rating.voltage.volts == 400
    assert rating.current.amperes == 16


def test_cee32_rating():
    rating = OutletCatalog.cee32_5p()

    assert rating.voltage.volts == 400
    assert rating.current.amperes == 32