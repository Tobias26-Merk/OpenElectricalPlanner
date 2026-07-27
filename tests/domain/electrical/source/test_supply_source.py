import pytest

from openep.domain.electrical.short_circuit import Impedance
from openep.domain.electrical.source import SupplySource


class DummySource(SupplySource):
    @property
    def nominal_voltage(self) -> float:
        return 400.0

    @property
    def impedance(self) -> Impedance:
        return Impedance(
            resistance=0.02,
            reactance=0.0,
        )


def test_short_circuit_current():
    source = DummySource()

    expected = (
        400.0
        / (
            (3**0.5)
            * 0.02
        )
    )

    assert source.short_circuit_current == pytest.approx(
        expected
    )