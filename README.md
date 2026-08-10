# PYLGF

**PYLGF** is a lightweight, modular game framework for building 2D games with Python and Pygame.

The framework is designed around a clean separation between the game implementation and the underlying engine. Game developers interact with the framework through well-defined interfaces while platform-specific implementations such as Pygame remain replaceable.

## Current Status

PYLGF is currently under active development.

The current implementation provides the foundational components required to build a game:

* Game lifecycle management
* Game engine and game loop
* Delta-time clock
* Entity system
* Input abstraction
* Pygame input implementation
* Physics utilities
* Collision detection
* Vector mathematics
* Renderer abstraction
* Pygame renderer
* Platform abstraction
* Pygame window and application support

Project generation, CLI tooling, examples, and additional framework features will be added in future development.

## Architecture

PYLGF is organized into independent modules:

```text
pylgf/
└── src/
    └── pylgf/
        ├── core/
        │   ├── clock.py
        │   ├── engine.py
        │   ├── game.py
        │   └── renderer.py
        │
        ├── entity/
        │   └── entity.py
        │
        ├── input/
        │   ├── input.py
        │   └── pygame_input.py
        │
        ├── physics/
        │   ├── collision.py
        │   ├── physics.py
        │   └── vector.py
        │
        ├── platform/
        │   └── pygame/
        │       ├── application.py
        │       └── window.py
        │
        └── render/
            ├── renderer.py
            └── pygame_renderer.py
```

The framework follows a dependency-injection approach where the core engine does not depend directly on concrete implementations such as Pygame input or rendering.

Conceptually:

```text
Game
  │
  ▼
Engine
  │
  ├── Input ────────► PygameInput
  │
  ├── Renderer ─────► PygameRenderer
  │
  ├── Physics
  │
  └── Platform ─────► Pygame
```

This allows individual implementations to be replaced without changing the core engine.

## Installation

Clone the repository and install the framework in editable mode:

```bash
python -m pip install -e ".[dev]"
```

The `dev` extra installs the development dependencies, including pytest.

## Development

Run the test suite with:

```bash
python -m pytest
```

## Requirements

* Python 3.10+
* Pygame 2.5+

## Roadmap

Planned development includes:

* Project scaffolding CLI
* Example games
* Additional platform implementations
* Additional renderer implementations
* Improved physics and collision systems
* Framework documentation
* Packaging and distribution
* Windows game packaging support

## License

License information will be added as the project matures.
