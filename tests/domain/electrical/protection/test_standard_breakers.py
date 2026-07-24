from openep.domain.electrical.protection import (
    b10,
    b13,
    b16,
    c16,
    c20,
    c32_3p,
)


def test_b10():
    assert b10().rated_current.amperes == 10


def test_b13():
    assert b13().rated_current.amperes == 13


def test_b16():
    assert b16().rated_current.amperes == 16


def test_c16():
    assert c16().rated_current.amperes == 16


def test_c20():
    assert c20().rated_current.amperes == 20


def test_c32():
    breaker = c32_3p()

    assert breaker.rated_current.amperes == 32
    assert breaker.poles.value == 3