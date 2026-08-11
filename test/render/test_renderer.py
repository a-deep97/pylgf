from pylgf.render import Renderer


class FakeRenderer(Renderer):
    """Concrete Renderer used only for testing the abstract interface."""

    def begin_frame(self):
        pass

    def clear(self):
        pass

    def draw(self, entities):
        pass

    def end_frame(self):
        pass


def test_renderer_can_be_created():
    renderer = FakeRenderer()

    assert renderer is not None


def test_renderer_lifecycle_methods():
    renderer = FakeRenderer()

    renderer.begin_frame()
    renderer.clear()
    renderer.draw([])
    renderer.end_frame()