"""
Clock — framework timing abstraction.

Responsible for calculating frame delta time and optionally
supporting fixed-step timing.

The Clock does not depend on Pygame.
"""

from __future__ import annotations

import time


class Clock:
    """
    Game timing controller.

    Parameters
    ----------
    max_dt:
        Maximum delta time returned by tick().

        This prevents very large time steps when the application
        is paused, minimized, or temporarily blocked.

    fixed_step:
        Optional fixed timestep.

        When provided, tick() returns this value instead of the
        measured frame delta.

    Example
    -------
        clock = Clock(max_dt=0.05)

        clock.start()

        while running:
            dt = clock.tick()
            game.update(dt)
    """

    def __init__(
        self,
        max_dt: float = 0.05,
        fixed_step: float | None = None,
    ):
        if max_dt <= 0:
            raise ValueError(
                "max_dt must be greater than zero"
            )

        if fixed_step is not None and fixed_step <= 0:
            raise ValueError(
                "fixed_step must be greater than zero"
            )

        self.max_dt = max_dt
        self.fixed_step = fixed_step

        self._last_time: float | None = None
        self._started = False

    # ==============================================================
    # Lifecycle
    # ==============================================================

    def start(self) -> None:
        """
        Start or restart the clock.

        This resets the timing reference used by tick().
        """

        self._last_time = time.perf_counter()
        self._started = True

    def reset(self) -> None:
        """
        Reset the clock.

        The next call to tick() will behave like the first tick
        after start().
        """

        self._last_time = None
        self._started = False

    # ==============================================================
    # Timing
    # ==============================================================

    def tick(self) -> float:
        """
        Return elapsed time since the previous tick.

        Returns
        -------
        float
            Delta time in seconds.

        Notes
        -----
        Delta time is clamped to max_dt.

        If fixed_step is configured, fixed_step is returned.
        """

        if not self._started:
            self.start()

            return (
                self.fixed_step
                if self.fixed_step is not None
                else 0.0
            )

        current_time = time.perf_counter()

        dt = current_time - self._last_time

        self._last_time = current_time

        # Prevent huge updates after pauses/window stalls.
        dt = min(dt, self.max_dt)

        if self.fixed_step is not None:
            return self.fixed_step

        return dt

    # ==============================================================
    # Properties
    # ==============================================================

    @property
    def started(self) -> bool:
        """
        Whether the clock has been started.
        """

        return self._started