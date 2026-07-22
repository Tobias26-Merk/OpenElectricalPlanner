from openep.foundation.identifiers.entity_id import EntityId


def test_create_new_entity_id():
    entity_id = EntityId.new()

    assert entity_id is not None
    assert str(entity_id)