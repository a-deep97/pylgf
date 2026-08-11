from unittest.mock import patch

from pylgf.platform.pygame import PygameApplication


def test_application_starts():
    application = PygameApplication()

    with patch(
        "pylgf.platform.pygame.application.pygame.init"
    ) as mock_init:

        application.start()

        mock_init.assert_called_once()

    assert application.running is True


def test_application_start_is_idempotent():
    application = PygameApplication()

    with patch(
        "pylgf.platform.pygame.application.pygame.init"
    ) as mock_init:

        application.start()
        application.start()

        mock_init.assert_called_once()


def test_application_stops():
    application = PygameApplication()

    with patch(
        "pylgf.platform.pygame.application.pygame.init"
    ), patch(
        "pylgf.platform.pygame.application.pygame.quit"
    ) as mock_quit:

        application.start()
        application.stop()

        mock_quit.assert_called_once()

    assert application.running is False


def test_application_stop_is_idempotent():
    application = PygameApplication()

    with patch(
        "pylgf.platform.pygame.application.pygame.quit"
    ) as mock_quit:

        application.stop()

        mock_quit.assert_not_called()


def test_application_context_manager():
    application = PygameApplication()

    with patch(
        "pylgf.platform.pygame.application.pygame.init"
    ), patch(
        "pylgf.platform.pygame.application.pygame.quit"
    ):

        with application:
            assert application.running is True

        assert application.running is False