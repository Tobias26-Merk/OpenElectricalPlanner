import pytest

from openep.standards.iec60364 import (
    CircuitCategory,
    IEC60364VoltageDropStandard,
)


def test_lighting_limit():
    assert (
        IEC60364VoltageDropStandard.maximum_voltage_drop(
            CircuitCategory.LIGHTING
        )
        == 3.0
    )


def test_socket_limit():
    assert (
        IEC60364VoltageDropStandard.maximum_voltage_drop(
            CircuitCategory.SOCKET_OUTLETS
        )
        == 5.0
    )


@pytest.mark.parametrize(
    ("category", "drop"),
    [
        (CircuitCategory.LIGHTING, 2.5),
        (CircuitCategory.SOCKET_OUTLETS, 4.0),
        (CircuitCategory.MOTOR, 5.0),
    ],
)
def test_complies(category, drop):
    assert IEC60364VoltageDropStandard.complies(
        category=category,
        voltage_drop_percent=drop,
    )


@pytest.mark.parametrize(
    ("category", "drop"),
    [
        (CircuitCategory.LIGHTING, 3.5),
        (CircuitCategory.SOCKET_OUTLETS, 5.5),
    ],
)
def test_not_complies(category, drop):
    assert not IEC60364VoltageDropStandard.complies(
        category=category,
        voltage_drop_percent=drop,
    )