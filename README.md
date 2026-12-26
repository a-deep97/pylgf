# PYLGF

**PYLGF** is a lightweight, modular game framework for building 2D games with Python and Pygame.

It separates your game from the engine underneath. You write a `Game` subclass, and the `Engine` runs the loop, with input, physics, rendering and platform objects passed in from outside.

## Status

PYLGF is under active development (version 0.1.0), and its API may change.

| Area | What is available |
|---|---|
| Core | `Engine`, `Game` lifecycle, delta-time `Clock` with optional fixed step |
| Entities | `Entity`, `Character`, `Player`, `Enemy`, `Projectile`, `Collectible`, `Item`, `Obstacle`, `Platform`, `Vehicle`, `Weapon` |
| Physics | Velocity, acceleration, gravity, forces, `Vector2` |
| Collision | Axis-aligned detection, simple resolution, `on_collision` callbacks |
| Input | `Input` interface and a Pygame keyboard and mouse implementation (`GameInput`) |
| Rendering | `Renderer` interface and `PygameRenderer` |
| Platform | Pygame application and window management |

## Requirements

* Python 3.10+
* Pygame 2.5+ (installed automatically)

## Setup

```bash
git clone https://github.com/a-deep97/pylgf.git
cd pylgf

python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1

python -m pip install -e ".[dev]"
```

The `dev` extra installs pytest.

## Sample games

Run these from the repository root.

### Snake

```bash
python -m sample.snake_game.main
```

| Key | Action |
|---|---|
| Space / Enter | Start |
| Arrow keys | Steer |
| R | Restart after game over |
| Escape | Quit from the game-over screen |

### Basketball

```bash
python -m sample.basketball.main
```

| Key | Action |
|---|---|
| Space / Enter | Start |
| Left / Right | Raise / lower the shot angle |
| Hold Space, then release | Charge and shoot |
| R | Restart after game over |
| Escape | Quit from the game-over screen |

## Writing a game

Subclass `Game` and implement five methods:

| Method | When it runs |
|---|---|
| `initialize()` | Once, when the engine starts |
| `setup()` | At the start of every round |
| `update(dt)` | Every frame during a round, with `dt` in seconds |
| `render()` | Every frame |
| `teardown()` | At the end of a round |

A minimal game with a box you can move:

```python
from pylgf import (
    Engine, Entity, Game, GameInput, Physics,
    PygameApplication, PygameRenderer, PygameWindow,
)


class BoxGame(Game):
    def initialize(self):
        pass

    def setup(self):
        self.box = Entity(x=100, y=100, width=40, height=40, physics_enabled=True)
        self.entities.append(self.box)

    def update(self, dt):
        direction = self.input.is_pressed("right") - self.input.is_pressed("left")
        self.box.set_velocity_x(direction * 200)

    def render(self):
        self.renderer.surface.fill("white", (self.box.x, self.box.y, self.box.w, self.box.h))

    def teardown(self):
        pass


def main():
    application = PygameApplication()
    window = PygameWindow(width=640, height=400, title="Box")
    application.start()
    window.create()  # the surface must exist before creating the renderer

    engine = Engine(
        width=640,
        height=400,
        application=application,
        window=window,
        input_handler=GameInput(),
        physics=Physics(),
        renderer=PygameRenderer(window.surface),
    )
    engine.run(BoxGame())


if __name__ == "__main__":
    main()
```

### Physics and collision

* Entities move under physics only when `physics_enabled=True`.
* Gravity applies only when `use_gravity=True` as well. The default is `Vector2(0, 1200)`, set through `Physics(gravity=...)`.
* Entities with `collider = True` receive `on_collision(other)` when they overlap.
* Overlapping entities are pushed apart when both are `solid` and at least one has physics enabled. Set `solid = False` to get the callback without the push.

## Architecture

```text
src/pylgf/
├── core/        clock.py, engine.py, game.py
├── entity/      entity.py and specialised entity types
├── input/       input.py (interface), game_input.py (Pygame)
├── physics/     physics.py, collision.py, vector.py
├── platform/    pygame/application.py, pygame/window.py
└── render/      renderer.py (interface), pygame_renderer.py
```

```text
Game ◄── Engine
           ├── Input            (GameInput)
           ├── Renderer         (PygameRenderer)
           ├── Physics
           ├── CollisionSystem
           └── Application and Window (Pygame)
```

Each frame, the engine reads input, calls `Game.update(dt)`, runs physics, resolves collisions, renders, and removes dead entities.

## Testing

```bash
python -m pytest
```

On a machine without a display, set `SDL_VIDEODRIVER=dummy` first.

## Known limitations

* Games currently draw through `renderer.surface`, so they still depend on Pygame.
* `PygameRenderer.draw()` expects `entity.pos`, which `Entity` does not provide.
* The engine reads events directly from Pygame.
* `GameInput` maps only the arrow keys, Space, Enter, Escape and R.

## Roadmap

* Renderer drawing primitives
* Improved collision control and composite colliders
* Project scaffolding CLI
* More example games
* Additional platform and renderer implementations
* Framework documentation
* Packaging and distribution, including Windows builds

## License

License information will be added as the project matures.