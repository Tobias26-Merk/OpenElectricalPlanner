import pytest

from openep.domain.electrical.equipment.transformer import Transformer
from openep.domain.electrical.value_objects import (
    ApparentPower,
    Frequency,
    Voltage,
)
from openep.foundation.value_objects.percentage import Percentage


def test_create_transformer():
    transformer = Transformer(
        name="TR1",
        primary_voltage=Voltage.from_volts(20000),
        secondary_voltage=Voltage.from_volts(400),
        rated_power=ApparentPower.from_kva(630),
        uk_percent=Percentage(6),
    )

    assert transformer.name == "TR1"
    assert transformer.primary_voltage == Voltage.from_volts(20000)
    assert transformer.secondary_voltage == Voltage.from_volts(400)
    assert transformer.rated_power.to_kva() == pytest.approx(630)
    assert transformer.uk_percent == Percentage(6)


def test_default_frequency():
    transformer = Transformer(
        name="TR1",
        primary_voltage=Voltage.from_volts(20000),
        secondary_voltage=Voltage.from_volts(400),
        rated_power=ApparentPower.from_kva(630),
        uk_percent=Percentage(6),
    )

    assert transformer.frequency == Frequency.from_hertz(50)


def test_invalid_name():
    with pytest.raises(ValueError):
        Transformer(
            name="",
            primary_voltage=Voltage.from_volts(20000),
            secondary_voltage=Voltage.from_volts(400),
            rated_power=ApparentPower.from_kva(630),
            uk_percent=Percentage(6),
        )


def test_string_representation():
    transformer = Transformer(
        name="TR1",
        primary_voltage=Voltage.from_volts(20000),
        secondary_voltage=Voltage.from_volts(400),
        rated_power=ApparentPower.from_kva(630),
        uk_percent=Percentage(6),
    )

    assert "TR1" in str(transformer)