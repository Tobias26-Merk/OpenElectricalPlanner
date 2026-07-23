from openep.domain.electrical.value_objects import (
    Current,
    CurrentType,
    ElectricalRating,
    Frequency,
    PhaseCount,
    Voltage,
)


def test_create_rating():
    rating = ElectricalRating(
        voltage=Voltage.from_volts(230),
        current=Current.from_amperes(16),
        frequency=Frequency.from_hertz(50),
        phases=PhaseCount.SINGLE,
        current_type=CurrentType.AC,
    )

    assert rating.voltage == Voltage.from_volts(230)
    assert rating.current == Current.from_amperes(16)
    assert rating.frequency == Frequency.from_hertz(50)
    assert rating.phases == PhaseCount.SINGLE
    assert rating.current_type == CurrentType.AC


def test_rating_string():
    rating = ElectricalRating(
        voltage=Voltage.from_volts(230),
        current=Current.from_amperes(16),
        frequency=Frequency.from_hertz(50),
        phases=PhaseCount.SINGLE,
        current_type=CurrentType.AC,
    )

    assert str(rating) == "230 V, 16 A, 50 Hz, 1-phase, AC"