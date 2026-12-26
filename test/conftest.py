import pytest

from pylgf import (
    Game,
    Entity,
)


# ============================================================
# Fake Game
# ============================================================

class FakeGame(Game):

    def __init__(self):
        super().__init__()

        self.initialize_called = False
        self.setup_called = False
        self.setup_count = 0
        self.update_called = False
        self.teardown_called = False
        self.teardown_count = 0
        self.last_dt = None

    def initialize(self):
        self.initialize_called = True

    def setup(self):
        self.setup_called = True
        self.setup_count += 1

    def update(self, dt):
        self.update_called = True
        self.last_dt = dt

    def teardown(self):
        self.teardown_called = True
        self.teardown_count += 1

    def render(self):
        pass


@pytest.fixture
def fake_game():
    return FakeGame()


# ============================================================
# Entity
# ============================================================

@pytest.fixture
def fake_entity():
    return Entity(
        x=0,
        y=0,
        width=10,
        height=10,
    )