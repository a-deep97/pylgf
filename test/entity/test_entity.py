import pytest

from pylgf.entity import Entity, Position


def test_position_requires_coordinates():
    with pytest.raises(TypeError):
        Position()


def test_position_values():
    position = Position(10.5, 20.5)

    assert position.x == 10.5
    assert position.y == 20.5


def test_entity_defaults():
    entity = Entity()

    assert entity.x == 0.0
    assert entity.y == 0.0
    assert entity.w == 0.0
    assert entity.h == 0.0
    assert entity.alive is True


def test_entity_initial_position():
    entity = Entity(
        x=100,
        y=200,
        width=50,
        height=75,
    )

    assert entity.x == 100
    assert entity.y == 200
    assert entity.w == 50
    assert entity.h == 75


def test_x_property():
    entity = Entity()

    entity.x = 100

    assert entity.x == 100
    assert entity.position.x == 100


def test_y_property():
    entity = Entity()

    entity.y = 200

    assert entity.y == 200
    assert entity.position.y == 200


def test_kill():
    entity = Entity()

    assert entity.alive is True

    entity.kill()

    assert entity.alive is False


def test_left():
    entity = Entity(x=10, width=50)

    assert entity.left == 10


def test_right():
    entity = Entity(x=10, width=50)

    assert entity.right == 60


def test_top():
    entity = Entity(y=20, height=40)

    assert entity.top == 20


def test_bottom():
    entity = Entity(y=20, height=40)

    assert entity.bottom == 60


def test_center_x():
    entity = Entity(x=10, width=50)

    assert entity.center[0] == 35


def test_center_y():
    entity = Entity(y=20, height=40)

    assert entity.center[1] == 40