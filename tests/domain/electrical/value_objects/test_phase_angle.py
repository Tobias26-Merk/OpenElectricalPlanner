import math

import pytest

from openep.domain.electrical.value_objects import PhaseAngle


def test_create_phase_angle():
    angle = PhaseAngle(30)

    assert angle.degrees == pytest.approx(30)


def test_phase_angle_is_immutable():
    angle = PhaseAngle(30)

    with pytest.raises(AttributeError):
        angle.degrees = 45


def test_phase_angle_radians():
    angle = PhaseAngle(180)

    assert angle.radians == pytest.approx(math.pi)


def test_phase_angle_sin():
    angle = PhaseAngle(30)

    assert angle.sin == pytest.approx(0.5)


def test_phase_angle_cos():
    angle = PhaseAngle(60)

    assert angle.cos == pytest.approx(0.5)


def test_phase_angle_tan():
    angle = PhaseAngle(45)

    assert angle.tan == pytest.approx(1.0)


def test_phase_angle_from_power_factor():
    angle = PhaseAngle.from_power_factor(1.0)

    assert angle.degrees == pytest.approx(0.0)


def test_invalid_power_factor():
    with pytest.raises(ValueError):
        PhaseAngle.from_power_factor(-0.1)

    with pytest.raises(ValueError):
        PhaseAngle.from_power_factor(1.1)


def test_add_phase_angle():
    angle = PhaseAngle(20) + PhaseAngle(10)

    assert angle.degrees == pytest.approx(30)


def test_subtract_phase_angle():
    angle = PhaseAngle(20) - PhaseAngle(10)

    assert angle.degrees == pytest.approx(10)


def test_phase_angle_string():
    angle = PhaseAngle(30)

    assert str(angle) == "30°"