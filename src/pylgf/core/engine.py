"""
Engine — central orchestrator for the game framework.

The Engine owns:

    - application lifecycle
    - game lifecycle
    - main loop
    - clock
    - input
    - physics
    - rendering

The Engine does not contain game-specific logic.

Pygame-specific functionality is provided through dependency
injection via the platform, input, and renderer implementations.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from .clock import Clock
from .game import Game
from ..physics.collision import CollisionSystem

if TYPE_CHECKING:
    from ..audio.audio import Audio
    from ..input.input import Input
    from ..physics.physics import Physics
    from ..render.renderer import Renderer
    from ..platform.pygame.application import PygameApplication
    from ..platform.pygame.window import PygameWindow


class Engine:
    """
    Main game engine.

    Parameters
    ----------
    width:
        Width of the game window.

    height:
        Height of the game window.

    title:
        Window title.

    application:
        Platform application implementation.

    window:
        Platform window implementation.

    input_handler:
        Input implementation.

    physics:
        Physics implementation.

    renderer:
        Renderer implementation.

    max_dt:
        Maximum delta time accepted by the clock.

    fixed_step:
        Optional fixed timestep.

    Example
    -------

        engine = Engine(
            width=800,
            height=600,
            title="My Game",
            application=application,
            window=window,
            input_handler=input_handler,
            physics=physics,
            renderer=renderer,
        )

        engine.run(MyGame())
    """

    def __init__(
        self,
        width: int = 640,
        height: int = 400,
        title: str = "Game",
        application: PygameApplication | None = None,
        window: PygameWindow | None = None,
        input_handler: Input | None = None,
        physics: Physics | None = None,
        renderer: Renderer | None = None,
        max_dt: float = 0.05,
        fixed_step: float | None = None,
        audio: Audio | None = None,
    ):
        # ----------------------------------------------------------
        # Configuration
        # ----------------------------------------------------------

        if width <= 0:
            raise ValueError(
                "Engine width must be greater than zero."
            )

        if height <= 0:
            raise ValueError(
                "Engine height must be greater than zero."
            )

        self.width = width
        self.height = height
        self.title = title

        # ----------------------------------------------------------
        # Platform
        # ----------------------------------------------------------

        self.application = application
        self.window = window

        # ----------------------------------------------------------
        # Subsystems
        # ----------------------------------------------------------

        self.input = input_handler
        self.physics = physics
        self.renderer = renderer
        self.audio = audio
        self.collision = CollisionSystem()

        # ----------------------------------------------------------
        # Timing
        # ----------------------------------------------------------

        self.clock = Clock(
            max_dt=max_dt,
            fixed_step=fixed_step,
        )

        # ----------------------------------------------------------
        # Game
        # ----------------------------------------------------------

        self.game: Game | None = None

        # ----------------------------------------------------------
        # Engine state
        # ----------------------------------------------------------

        self._running = False
        self._round_active = False
        self._loaded = False

    # ==============================================================
    # Application lifecycle
    # ==============================================================

    def run(
        self,
        game: Game,
    ) -> None:
        """
        Start the engine and run the supplied game.

        Lifecycle:

            application.start()
            window.create()
            game.initialize()
            start_round()
            main loop
            stop()
        """

        if self._running:
            raise RuntimeError(
                "Engine is already running."
            )

        if game is None:
            raise ValueError(
                "A Game instance is required."
            )

        self.game = game

        try:
            self._initialize_platform()
            self._configure_game()

            # ------------------------------------------------------
            # Application-level initialization
            # ------------------------------------------------------

            self.game.initialize()

            self._loaded = True

            # ------------------------------------------------------
            # Start first round
            # ------------------------------------------------------

            self.start_round()

            # ------------------------------------------------------
            # Main loop
            # ------------------------------------------------------

            self._running = True

            self._main_loop()

        finally:
            self._shutdown()

    def stop(self) -> None:
        """
        Stop the engine.

        If a round is currently active, it is ended first.
        """

        if not self._running:
            return

        if self._round_active:
            self.end_round()

        self._running = False

    # ==============================================================
    # Platform initialization
    # ==============================================================

    def _initialize_platform(self) -> None:
        """
        Initialize the platform and create the game window.
        """

        if self.application is not None:

            if not self.application.running:
                self.application.start()

        if self.window is not None:

            if not self.window.is_open:
                self.window.create()

    # ==============================================================
    # Game configuration
    # ==============================================================

    def _configure_game(self) -> None:
        """
        Inject framework services into the Game instance.
        """

        if self.game is None:
            raise RuntimeError(
                "No game has been assigned."
            )

        self.game.engine = self

        self.game.entities = []

        self.game.input = self.input

        self.game.physics = self.physics

        self.game.renderer = self.renderer

    # ==============================================================
    # Round lifecycle
    # ==============================================================

    def start_round(self) -> None:
        """
        Start a new game round.

        Resets entities and calls Game.setup().
        """

        if not self._loaded:
            raise RuntimeError(
                "Engine.run(game) must be called before "
                "start_round()."
            )

        if self.game is None:
            raise RuntimeError(
                "No game has been assigned."
            )

        # End an existing round first.
        if self._round_active:
            self.end_round()

        # Reset round entities.
        self.game.entities = []

        # Game-specific round setup.
        self.game.setup()

        self._round_active = True

        # Reset timing.
        self.clock.start()

    def end_round(self) -> None:
        """
        End the current game round.

        Game.update() will no longer be called until another
        round is started.
        """

        if not self._round_active:
            return

        if self.game is None:
            return

        self._round_active = False

        self.game.teardown()

    def replay(self) -> None:
        """
        End the current round and start a new one.
        """

        if self._round_active:
            self.end_round()

        self.start_round()

    # ==============================================================
    # Main loop
    # ==============================================================

    def _main_loop(self) -> None:

        while self._running:

            self._process_input()

            if not self._running:
                break

            dt = self.clock.tick()

            if self._round_active:
                self._update(dt)

            self._render()

            # Clear one-frame input states
            if self.input is not None:
                self.input.update()

    # ==============================================================
    # Input
    # ==============================================================

    def _process_input(self) -> None:
        """
        Process platform input events.
        """

        if self.input is None:
            return

        import pygame

        events = pygame.event.get()

        # Handle engine-level events.
        for event in events:
            if event.type == pygame.QUIT:
                self.stop()
                return

        # Give events to the input system.
        self.input.process_events(events)

    # ==============================================================
    # Update
    # ==============================================================

    def _update(
        self,
        dt: float,
    ) -> None:
        """
        Update game logic and physics.
        """

        if self.game is None:
            return

        # ----------------------------------------------------------
        # Game logic
        # ----------------------------------------------------------

        self.game.update(dt)

        # ----------------------------------------------------------
        # Physics
        # ----------------------------------------------------------

        if self.physics is not None:

            self.physics.update(
                self.game.entities,
                dt,
            )

        #----------------------------------------------------------
        # Collision
        #----------------------------------------------------------

        self.collision.update(
            self.game.entities,
        )

        self._play_sounds()

    def _play_sounds(self) -> None:
        """Play the sounds entities asked for during this frame."""

        for entity in self.game.entities:
            take = getattr(entity, "take_pending_sounds", None)

            if take is None:
                continue

            # Always drain the queue, even with no audio backend.
            for sound in take():
                if self.audio is not None:
                    self.audio.play(sound)

    # ==============================================================
    # Rendering
    # ==============================================================

    def _render(self):
        """
        Render the current game state.
        """
        self.renderer.begin_frame()

        if self.game:
            self.game.render()

        self.renderer.end_frame()

        self._remove_dead_entities()

    def _remove_dead_entities(self) -> None:
        """
        Remove entities marked as not alive.
        """

        if self.game is None:
            return

        self.game.entities = [
            entity
            for entity in self.game.entities
            if getattr(
                entity,
                "alive",
                True,
            )
        ]

    # ==============================================================
    # Shutdown
    # ==============================================================

    def _shutdown(self) -> None:
        """
        Shut down the engine and platform resources.
        """

        try:
            if self._round_active:
                self.end_round()

        finally:

            self._running = False

            # ------------------------------------------------------
            # Close window
            # ------------------------------------------------------

            if self.window is not None:

                if self.window.is_open:
                    self.window.close()

            # ------------------------------------------------------
            # Stop platform
            # ------------------------------------------------------

            if self.application is not None:

                if self.application.running:
                    self.application.stop()

            # ------------------------------------------------------
            # Reset engine state
            # ------------------------------------------------------

            self._loaded = False

    # ==============================================================
    # Properties
    # ==============================================================

    @property
    def running(self) -> bool:
        """
        Whether the engine main loop is currently running.
        """

        return self._running

    @property
    def round_active(self) -> bool:
        """
        Whether a game round is currently active.
        """

        return self._round_active