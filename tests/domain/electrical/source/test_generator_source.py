from openep.domain.electrical.source import GeneratorSource


def test_generator_nominal_voltage():
    source = GeneratorSource(
        rated_power_va=2_000_000,
        nominal_voltage=400,
        xd_pp_percent=15,
    )

    assert source.nominal_voltage == 400


def test_generator_impedance():
    source = GeneratorSource(
        rated_power_va=2_000_000,
        nominal_voltage=400,
        xd_pp_percent=15,
    )

    assert source.source_impedance > 0.0


def test_generator_short_circuit_current():
    source = GeneratorSource(
        rated_power_va=2_000_000,
        nominal_voltage=400,
        xd_pp_percent=15,
    )

    assert source.short_circuit_current > 0.0