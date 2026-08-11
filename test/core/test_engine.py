from unittest.mock import Mock

import pytest

from pylgf.core.engine import Engine


@pytest.fixture
def application():
    app = Mock()
    app.running = False
    return app


@pytest.fixture
def window():
    win = Mock()
    win.is_open = False
    return win


@pytest.fixture
def input_handler():
    handler = Mock()
    return handler


@pytest.fixture
def physics():
    physics = Mock()
    return physics


@pytest.fixture
def renderer():
    renderer = Mock()
    return renderer


@pytest.fixture
def engine(
    application,
    window,
    input_handler,
    physics,
    renderer,
):
    return Engine(
        width=800,
        height=600,
        title="Test Game",
        application=application,
        window=window,
        input_handler=input_handler,
        physics=physics,
        renderer=renderer,
    )


def test_engine_configuration(engine):
    assert engine.width == 800
    assert engine.height == 600
    assert engine.title == "Test Game"


def test_engine_initial_state(engine):
    assert engine.game is None
    assert engine.running is False
    assert engine.round_active is False
    assert engine._loaded is False


def test_start_round_requires_loaded_engine(engine):
    with pytest.raises(RuntimeError):
        engine.start_round()


def test_run_configures_game(
    engine,
    application,
    window,
    fake_game,
):
    # Prevent the real loop from running.
    engine._main_loop = Mock()

    engine.run(fake_game)

    assert fake_game.engine is engine
    assert fake_game.input is engine.input
    assert fake_game.physics is engine.physics
    assert fake_game.renderer is engine.renderer


def test_run_calls_initialize_once(
    engine,
    fake_game,
):
    engine._main_loop = Mock()

    engine.run(fake_game)

    assert fake_game.initialize_called is True


def test_start_round_calls_setup(engine, fake_game):

    engine.game = fake_game
    engine._loaded = True

    engine.start_round()

    assert fake_game.setup_count == 1
    assert engine.round_active is True


def test_end_round_calls_teardown(
    engine,
    fake_game,
):
    engine._main_loop = Mock()

    engine.run(fake_game)

    engine.end_round()

    assert fake_game.teardown_called is True
    assert engine.round_active is False


def test_end_round_when_not_active_does_nothing(
    engine,
    fake_game,
):
    engine._main_loop = Mock()

    engine.run(fake_game)

    engine.end_round()
    engine.end_round()

    assert fake_game.teardown_called == 1


def test_replay_starts_new_round(engine, fake_game):

    engine.game = fake_game
    engine._loaded = True
    engine._round_active = True

    fake_game.setup_count = 1

    engine.replay()

    assert fake_game.teardown_count == 1
    assert fake_game.setup_count == 2
    assert engine.round_active is True


def test_round_resets_entities(
    engine,
    fake_game,
    fake_entity,
):
    engine._main_loop = Mock()

    fake_game.entities.append(fake_entity)

    engine.run(fake_game)

    assert fake_game.entities == []


def test_stop_ends_active_round(
    engine,
    fake_game,
):
    engine._main_loop = Mock()

    engine.run(fake_game)

    engine.stop()

    assert fake_game.teardown_called is True
    assert engine.round_active is False