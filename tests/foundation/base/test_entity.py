from openep.foundation.base.entity import Entity
from openep.foundation.identifiers.entity_id import EntityId


def test_entities_with_same_id_are_equal():
    entity_id = EntityId.new()

    entity1 = Entity(entity_id)
    entity2 = Entity(entity_id)

    assert entity1 == entity2


def test_entities_with_different_ids_are_not_equal():
    entity1 = Entity()
    entity2 = Entity()

    assert entity1 != entity2