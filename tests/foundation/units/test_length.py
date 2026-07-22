from openep.foundation.units.length import Length


def test_create_from_meters():
    length = Length.from_meters(2.5)

    assert length.to_millimeters() == 2500


def test_add_lengths():
    a = Length.from_meters(2)
    b = Length.from_meters(3)

    c = a + b

    assert c.to_meters() == 5


def test_subtract_lengths():
    a = Length.from_meters(5)
    b = Length.from_meters(2)

    c = a - b

    assert c.to_meters() == 3