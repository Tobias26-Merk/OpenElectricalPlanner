from openep.domain.electrical.short_circuit import (
    EquivalentImpedance,
    Impedance,
)


def test_parallel_impedance_is_smaller():
    z1 = EquivalentImpedance.from_impedance(
        Impedance(1.0, 0.0)
    )

    z2 = EquivalentImpedance.from_impedance(
        Impedance(1.0, 0.0)
    )

    zp = z1.parallel(z2)

    assert abs(zp.magnitude - 0.5) < 1e-9