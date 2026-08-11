from pylgf.physics.collision import (
    Bounds,
    get_bounds,
    intersects,
)


def test_bounds_values():
    bounds = Bounds(
        left=10,
        top=20,
        right=50,
        bottom=60,
    )

    assert bounds.left == 10
    assert bounds.top == 20
    assert bounds.right == 50
    assert bounds.bottom == 60


def test_intersecting_bounds():
    a = Bounds(0, 0, 50, 50)
    b = Bounds(25, 25, 75, 75)

    assert intersects(a, b) is True


def test_non_intersecting_bounds():
    a = Bounds(0, 0, 50, 50)
    b = Bounds(100, 100, 150, 150)

    assert intersects(a, b) is False


def test_entity_bounds(fake_entity):
    fake_entity.pos.x = 10
    fake_entity.pos.y = 20
    fake_entity.w = 50
    fake_entity.h = 40

    bounds = get_bounds(fake_entity)

    assert bounds.left == 10
    assert bounds.top == 20
    assert bounds.right == 60
    assert bounds.bottom == 60