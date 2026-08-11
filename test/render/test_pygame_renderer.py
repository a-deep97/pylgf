import pygame
from unittest.mock import Mock, patch
from pylgf.render import PygameRenderer


def test_renderer_can_be_created():
    surface = Mock()

    renderer = PygameRenderer(surface)

    assert renderer is not None


def test_begin_frame():
    surface = Mock()

    renderer = PygameRenderer(surface)

    renderer.begin_frame()

    surface.fill.assert_called_once()


@patch(
    "pylgf.render.pygame_renderer.pygame.draw.rect"
)
def test_draw_entity(mock_draw_rect):
    surface = Mock()

    renderer = PygameRenderer(surface)

    entity = Mock()

    entity.alive = True
    entity.pos.x = 10
    entity.pos.y = 20
    entity.w = 50
    entity.h = 40
    entity.color = "white"

    renderer.draw([entity])

    mock_draw_rect.assert_called_once()


@patch(
    "pylgf.render.pygame_renderer.pygame.draw.rect"
)
def test_dead_entity_is_not_drawn(mock_draw_rect):
    surface = Mock()

    renderer = PygameRenderer(surface)

    entity = Mock()

    entity.alive = False

    renderer.draw([entity])

    mock_draw_rect.assert_not_called()


def test_end_frame(monkeypatch):
    surface = Mock()
    renderer = PygameRenderer(surface)

    flip = Mock()

    monkeypatch.setattr(
        pygame.display,
        "flip",
        flip,
    )

    renderer.end_frame()