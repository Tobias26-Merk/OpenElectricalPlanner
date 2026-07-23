from openep.domain.electrical.value_objects import (
    ApparentPower,
    Load,
    PowerFactor,
)


def test_active_power():
    load = Load(
        apparent_power=ApparentPower.from_va(2300),
        power_factor=PowerFactor(1.0),
    )

    assert load.active_power.watts == 2300


def test_reactive_power():
    load = Load(
        apparent_power=ApparentPower.from_va(1000),
        power_factor=PowerFactor(0.8),
    )

    assert round(load.reactive_power, 1) == 600.0


def test_invalid_power_factor():
    try:
        PowerFactor(1.5)
        assert False
    except ValueError:
        pass


def test_invalid_apparent_power():
    try:
        ApparentPower(-100)
        assert False
    except ValueError:
        pass