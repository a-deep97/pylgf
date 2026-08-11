from unittest.mock import Mock, patch

import pytest

from pylgf.platform.pygame import PygameWindow


def test_window_configuration():
    window = PygameWindow(
        width=800,
        height=600,
        title="Test Game",
    )

    assert window.width == 800
    assert window.height == 600
    assert window.title == "Test Game"
    assert window.is_open is False


def test_invalid_width():
    with pytest.raises(ValueError):
        PygameWindow(width=0, height=600)


def test_invalid_height():
    with pytest.raises(ValueError):
        PygameWindow(width=800, height=0)


def test_create_requires_pygame():
    window = PygameWindow()

    with patch(
        "pylgf.platform.pygame.window.pygame.get_init",
        return_value=False,
    ):
        with pytest.raises(RuntimeError):
            window.create()


def test_create_window():
    surface = Mock()

    window = PygameWindow(
        width=800,
        height=600,
        title="Test Game",
    )

    with patch(
        "pylgf.platform.pygame.window.pygame.get_init",
        return_value=True,
    ), patch(
        "pylgf.platform.pygame.window.pygame.display.set_mode",
        return_value=surface,
    ) as mock_set_mode, patch(
        "pylgf.platform.pygame.window.pygame.display.set_caption"
    ) as mock_caption:

        window.create()

        mock_set_mode.assert_called_once()
        mock_caption.assert_called_once_with(
            "Test Game"
        )

    assert window.is_open is True
    assert window.surface is surface


def test_surface_before_create_raises():
    window = PygameWindow()

    with pytest.raises(RuntimeError):
        _ = window.surface


def test_close_window():
    surface = Mock()

    window = PygameWindow()

    with patch(
        "pylgf.platform.pygame.window.pygame.get_init",
        return_value=True,
    ), patch(
        "pylgf.platform.pygame.window.pygame.display.set_mode",
        return_value=surface,
    ), patch(
        "pylgf.platform.pygame.window.pygame.display.set_caption"
    ), patch(
        "pylgf.platform.pygame.window.pygame.display.quit"
    ) as mock_quit:

        window.create()
        window.close()

        mock_quit.assert_called_once()

    assert window.is_open is False


def test_set_title():
    window = PygameWindow(
        title="Old Title"
    )

    with patch(
        "pylgf.platform.pygame.window.pygame.get_init",
        return_value=True,
    ), patch(
        "pylgf.platform.pygame.window.pygame.display.set_mode",
        return_value=Mock(),
    ), patch(
        "pylgf.platform.pygame.window.pygame.display.set_caption"
    ):

        window.create()

    with patch(
        "pylgf.platform.pygame.window.pygame.display.set_caption"
    ) as mock_caption:

        window.set_title("New Title")

        mock_caption.assert_called_once_with(
            "New Title"
        )

    assert window.title == "New Title"