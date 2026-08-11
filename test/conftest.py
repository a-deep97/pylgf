import pytest

from pylgf import (
    Engine,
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

@pytest.fixture
def fake_game():
    return FakeGame()


# ============================================================
# Fake Input
# ============================================================

class FakeInput:

    def __init__(self):
        self.process_events_called = False

    def process_events(self):
        self.process_events_called = True


@pytest.fixture
def input_handler():
    return FakeInput()


# ============================================================
# Fake Physics
# ============================================================

class FakePhysics:
    pass


@pytest.fixture
def physics():
    return FakePhysics()


# ============================================================
# Fake Renderer
# ============================================================

class FakeRenderer:

    def __init__(self):
        self.draw_called = False

    def draw(self, ctx, entities):
        self.draw_called = True


@pytest.fixture
def renderer():
    return FakeRenderer()


# ============================================================
# Fake Canvas
# ============================================================

class FakeCanvas:

    def __init__(self):
        self.width = 0
        self.height = 0

    def getContext(self, context):
        return FakeContext()


class FakeContext:

    def clearRect(self, *args):
        pass

    def fillRect(self, *args):
        pass


# ============================================================
# Engine
# ============================================================

@pytest.fixture
def engine(input_handler, physics, renderer):
    return Engine(
        canvas_id="test-canvas",
        width=800,
        height=600,
        physics=physics,
        input_handler=input_handler,
        renderer=renderer,
    )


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