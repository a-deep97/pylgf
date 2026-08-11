import math

import pytest

from pylgf.physics import Vector2


def test_vector_defaults():
    vector = Vector2()

    assert vector.x == 0
    assert vector.y == 0


def test_vector_values():
    vector = Vector2(3, 4)

    assert vector.x == 3
    assert vector.y == 4


def test_vector_addition():
    a = Vector2(1, 2)
    b = Vector2(3, 4)

    result = a + b

    assert result.x == 4
    assert result.y == 6


def test_vector_subtraction():
    a = Vector2(5, 7)
    b = Vector2(2, 3)

    result = a - b

    assert result.x == 3
    assert result.y == 4


def test_vector_scalar_multiplication():
    vector = Vector2(2, 3)

    result = vector * 2

    assert result.x == 4
    assert result.y == 6


def test_vector_magnitude():
    vector = Vector2(3, 4)

    assert vector.magnitude() == pytest.approx(5)


def test_vector_normalized():
    vector = Vector2(3, 4)

    result = vector.normalized()

    assert result.x == pytest.approx(0.6)
    assert result.y == pytest.approx(0.8)


def test_zero_vector_normalized():
    vector = Vector2(0, 0)

    result = vector.normalized()

    assert result.x == 0
    assert result.y == 0


def test_dot_product():
    a = Vector2(1, 2)
    b = Vector2(3, 4)

    assert a.dot(b) == 11


def test_distance():
    a = Vector2(0, 0)
    b = Vector2(3, 4)

    assert a.distance(b) == pytest.approx(5)


def test_copy():
    vector = Vector2(10, 20)

    result = vector.copy()

    assert result.x == 10
    assert result.y == 20
    assert result is not vector