from unittest.mock import patch

import pytest

from pylgf.core.clock import Clock


def test_clock_rejects_invalid_max_dt():
    with pytest.raises(ValueError):
        Clock(max_dt=0)


def test_clock_starts():
    clock = Clock()

    clock.start()

    assert clock._last_time is not None


@patch(
    "pylgf.core.clock.time.perf_counter"
)
def test_clock_tick(mock_time):
    mock_time.side_effect = [
        10.0,
        10.016,
    ]

    clock = Clock(max_dt=0.05)

    clock.start()

    dt = clock.tick()

    assert dt == pytest.approx(0.016)


@patch(
    "pylgf.core.clock.time.perf_counter"
)
def test_clock_clamps_delta_time(mock_time):
    mock_time.side_effect = [
        10.0,
        10.5,
    ]

    clock = Clock(max_dt=0.05)

    clock.start()

    dt = clock.tick()

    assert dt == pytest.approx(0.05)


@patch(
    "pylgf.core.clock.time.perf_counter"
)
def test_clock_fixed_step(mock_time):
    mock_time.side_effect = [
        10.0,
        10.016,
    ]

    clock = Clock(
        max_dt=0.05,
        fixed_step=0.01,
    )

    clock.start()

    dt = clock.tick()

    assert dt == pytest.approx(0.01)