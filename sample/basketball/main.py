"""Entry point for the 2D Basketball game."""

from pylgf import (
PygameAudio,
Engine,
GameInput,
Physics,
PygameRenderer,
PygameWindow,
)

from pylgf.physics.vector import Vector2
from pylgf.platform.pygame.application import PygameApplication

from .basketball_game.game import BasketballGame
from .basketball_game.constants import (
WINDOW_WIDTH,
WINDOW_HEIGHT,
)

def main() -> None:
    """Create the framework and start the basketball game."""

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
        title="pylgf Basketball",
    )

    # ----------------------------------------------------------
    # Input
    # ----------------------------------------------------------

    input_handler = GameInput()

    # ----------------------------------------------------------
    # Physics
    # ----------------------------------------------------------

    # Positive Y represents downward movement.
    physics = Physics(
        gravity=Vector2(0.0, 980.0),
    )

    # ----------------------------------------------------------
    # Renderer
    # ----------------------------------------------------------

    # The window must be created before accessing its surface.
    application.start()
    window.create()

    renderer = PygameRenderer(
        window.surface,
    )

    # ----------------------------------------------------------
    # Engine
    # ----------------------------------------------------------

    engine = Engine(
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
        title="pylgf Basketball",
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

    game = BasketballGame()

    # ----------------------------------------------------------
    # Start
    # ----------------------------------------------------------

    engine.run(game)


if __name__ == "__main__":
    main()
