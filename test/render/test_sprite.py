from unittest.mock import patch

import pygame
import pytest

from pylgf import Entity, PygameRenderer, Sprite

RED = (255, 0, 0, 255)
BLUE = (0, 0, 255, 255)
WHITE = (255, 255, 255, 255)


@pytest.fixture
def renderer(monkeypatch):
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    pygame.display.init()
    yield PygameRenderer(pygame.display.set_mode((100, 100)))
    pygame.display.quit()


@pytest.fixture
def image_path(tmp_path):
    """A 2x1 image: red on the left, blue on the right."""
    image = pygame.Surface((2, 1))
    image.set_at((0, 0), RED)
    image.set_at((1, 0), BLUE)
    path = tmp_path / "two.png"
    pygame.image.save(image, str(path))
    return path


def make_entity(visual=None):
    entity = Entity(x=10, y=10, width=20, height=20)
    entity.visual = visual
    return entity


def test_entity_without_visual_is_a_rectangle(renderer):
    renderer.draw([make_entity()])

    assert renderer.surface.get_at((15, 15)) == WHITE


def test_sprite_is_scaled_to_the_entity(renderer, image_path):
    renderer.draw([make_entity(Sprite(image_path))])

    assert renderer.surface.get_at((12, 25)) == RED
    assert renderer.surface.get_at((28, 25)) == BLUE


def test_sprite_can_be_flipped(renderer, image_path):
    renderer.draw([make_entity(Sprite(image_path, flip_x=True))])

    assert renderer.surface.get_at((12, 15)) == BLUE


def test_image_is_loaded_once(renderer, image_path):
    entity = make_entity(Sprite(image_path))

    with patch("pygame.image.load", wraps=pygame.image.load) as load:
        renderer.draw([entity])
        renderer.draw([entity])

    assert load.call_count == 1


def test_missing_image_raises(renderer, tmp_path):
    with pytest.raises(FileNotFoundError):
        renderer.draw([make_entity(Sprite(tmp_path / "missing.png"))])
