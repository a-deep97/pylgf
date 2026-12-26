from unittest.mock import Mock

import pytest

from pylgf.entity.entity import Entity
from pylgf.physics import Physics, Vector2


def test_physics_can_be_created():
    physics = Physics()

    assert physics is not None


def test_physics_updates_entities():
    entity = Entity(
        x=0,
        y=0,
        physics_enabled=True,
        use_gravity=True,
    )

    physics = Physics(
        gravity=Vector2(0, 10),
    )

    physics.update(
        [entity],
        1.0,
    )

    assert entity.y == 10


def test_physics_skips_disabled_entities():
    entity = Entity(use_gravity=True)

    Physics(gravity=Vector2(0, 10)).update([entity], 1.0)

    assert entity.y == 0