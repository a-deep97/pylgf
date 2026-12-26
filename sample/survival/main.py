"""Entry point for the survival game."""

from __future__ import annotations

from pylgf import (
    PygameAudio,
    Engine,
    Physics,
    PygameApplication,
    PygameRenderer,
    PygameWindow,
)
from pylgf.input.game_input import GameInput

from .survival.game import SurvivalGame
from .survival.constants import (
    BACKGROUND_COLOR,
    WINDOW_HEIGHT,
    WINDOW_TITLE,
    WINDOW_WIDTH,
)


def main() -> None:
    """Run the survival game."""

    # ----------------------------------------------------------
    # Application
    # ----------------------------------------------------------

    application = PygameApplication()

    # ----------------------------------------------------------
    # Window
    # ----------------------------------------------------------

    window = PygameWindow(
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
        title=WINDOW_TITLE,
    )

    # ----------------------------------------------------------
    # Input
    # ----------------------------------------------------------

    input_handler = GameInput()

    # ----------------------------------------------------------
    # Physics
    # ----------------------------------------------------------

    physics = Physics()

    # ----------------------------------------------------------
    # Create window BEFORE renderer
    # ----------------------------------------------------------

    application.start()
    window.create()

    # Renderer needs the actual pygame Surface.
    renderer = PygameRenderer(
        window.surface,
        background=BACKGROUND_COLOR,
    )

    # ----------------------------------------------------------
    # Engine
    # ----------------------------------------------------------

    engine = Engine(
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
        title=WINDOW_TITLE,
        application=application,
        window=window,
        input_handler=input_handler,
        physics=physics,
        renderer=renderer,
        audio=PygameAudio(),
    )

    # ----------------------------------------------------------
    # Game
    # ----------------------------------------------------------

    game = SurvivalGame()

    engine.run(game)


if __name__ == "__main__":
    main()