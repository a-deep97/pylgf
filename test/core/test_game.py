from pylgf import Game
from pylgf import Entity


class SampleGame(Game):

    def initialize(self):
        self.initialized = True

    def setup(self):
        self.setup_called = True

    def update(self, dt):
        self.update_called = True
        self.last_dt = dt

    def teardown(self):
        self.teardown_called = True

    def render(self):
        pass


def test_game_initializes_empty_entities():
    game = SampleGame()

    assert game.entities == []


def test_game_can_add_entity():
    game = SampleGame()
    entity = Entity()

    game.entities.append(entity)

    assert len(game.entities) == 1
    assert game.entities[0] is entity


def test_game_lifecycle_methods_can_be_called():
    game = SampleGame()

    game.initialize()
    game.setup()
    game.update(0.016)
    game.teardown()

    assert game.initialized is True
    assert game.setup_called is True
    assert game.update_called is True
    assert game.last_dt == 0.016
    assert game.teardown_called is True