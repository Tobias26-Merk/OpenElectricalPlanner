import pytest

from openep.domain.electrical.value_objects import CrossSection


def test_create_cross_section():
    cs = CrossSection.from_mm2(2.5)

    assert cs.square_millimeters == 2.5


def test_cross_section_is_immutable():
    cs = CrossSection.from_mm2(4)

    with pytest.raises(Exception):
        cs.square_millimeters = 6


def test_negative_cross_section():
    with pytest.raises(ValueError):
        CrossSection.from_mm2(-2.5)


def test_zero_cross_section():
    with pytest.raises(ValueError):
        CrossSection.from_mm2(0)


def test_cross_section_string():
    assert str(CrossSection.from_mm2(16)) == "16 mm²"