"""Entry point for the Snake game."""

from pylgf import (
    PygameAudio,
    Engine,
    GameInput,
    Physics,
    PygameApplication,
    PygameRenderer,
    PygameWindow,
)

from sample.snake_game.snake_game.game import SnakeGame
from sample.snake_game.snake_game.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
)


def main() -> None:
    """Create the framework and start Snake."""

    application = PygameApplication()

    window = PygameWindow(
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
        title="pylgf Snake",
    )

    # Create the platform before accessing window.surface.
    application.start()
    window.create()

    input_handler = GameInput()

    physics = Physics()

    renderer = PygameRenderer(
        window.surface,
    )

    engine = Engine(
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
        title="pylgf Snake",
        application=application,
        window=window,
        input_handler=input_handler,
        physics=physics,
        renderer=renderer,
        audio=PygameAudio(),
    )

    game = SnakeGame()

    engine.run(game)


if __name__ == "__main__":
    main()