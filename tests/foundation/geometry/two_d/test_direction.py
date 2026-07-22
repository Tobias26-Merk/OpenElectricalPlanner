from openep.foundation.geometry.two_d.direction import Direction


def test_east():
    assert Direction.east().angle == 0


def test_north():
    assert Direction.north().angle == 90


def test_west():
    assert Direction.west().angle == 180


def test_south():
    assert Direction.south().angle == 270


def test_from_components():
    direction = Direction.from_components(0, 1)

    assert round(direction.angle) == 90