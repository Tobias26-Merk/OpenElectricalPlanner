from openep.domain.electrical.protection.standard_breakers import (
    b10,
    b13,
    b16,
    c16,
    c20,
    c32_3p,
)


def test_b10():
    breaker = b10()

    assert breaker.designation == "B10"


def test_b13():
    breaker = b13()

    assert breaker.designation == "B13"


def test_b16():
    breaker = b16()

    assert breaker.designation == "B16"


def test_c16():
    breaker = c16()

    assert breaker.designation == "C16"


def test_c20():
    breaker = c20()

    assert breaker.designation == "C20"


def test_c32():
    breaker = c32_3p()

    assert breaker.designation == "C32"
    assert breaker.is_three_phase