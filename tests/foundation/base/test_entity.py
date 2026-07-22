from dataclasses import dataclass

from openep.foundation.base.entity import Entity


@dataclass(eq=False)
class ExampleEntity(Entity):
    name: str = ""


def test_entities_with_same_id_are_equal():
    entity1 = ExampleEntity(name="A")
    entity2 = ExampleEntity(name="B")

    object.__setattr__(entity2, "id", entity1.id)

    assert entity1 == entity2


def test_entities_with_different_ids_are_not_equal():
    entity1 = ExampleEntity(name="A")
    entity2 = ExampleEntity(name="B")

    assert entity1 != entity2