import pygame

from pylgf.input import GameInput


def test_pygame_input_can_be_created():
    input_handler = GameInput()

    assert input_handler is not None


def test_key_down_event_is_processed():
    input_handler = GameInput()

    event = pygame.event.Event(
        pygame.KEYDOWN,
        {"key": pygame.K_LEFT},
    )

    input_handler.process_events([event])

    assert input_handler.is_pressed("left")


def test_key_up_event_is_processed():
    input_handler = GameInput()

    down = pygame.event.Event(
        pygame.KEYDOWN,
        {"key": pygame.K_LEFT},
    )

    up = pygame.event.Event(
        pygame.KEYUP,
        {"key": pygame.K_LEFT},
    )

    input_handler.process_events([down])
    input_handler.process_events([up])

    assert not input_handler.is_pressed("left")