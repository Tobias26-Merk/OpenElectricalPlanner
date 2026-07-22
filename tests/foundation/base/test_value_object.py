from dataclasses import dataclass

from openep.foundation.base.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class ExampleValue(ValueObject):
    value: int


def test_value_objects_are_equal():
    assert ExampleValue(10) == ExampleValue(10)


def test_value_objects_are_not_equal():
    assert ExampleValue(10) != ExampleValue(20)