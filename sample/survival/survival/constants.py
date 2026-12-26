"""Constants for the survival game."""

# ----------------------------------------------------------
# Window
# ----------------------------------------------------------

WINDOW_WIDTH = 900
WINDOW_HEIGHT = 600
WINDOW_TITLE = "PYLGF - Survival"

# ----------------------------------------------------------
# World
# ----------------------------------------------------------

GROUND_Y = 520

# ----------------------------------------------------------
# Player
# ----------------------------------------------------------

PLAYER_WIDTH = 40
PLAYER_HEIGHT = 70

PLAYER_X = 120
PLAYER_Y = GROUND_Y - PLAYER_HEIGHT

PLAYER_SPEED = 300.0
PLAYER_JUMP_FORCE = 600.0

# ----------------------------------------------------------
# Enemy
# ----------------------------------------------------------

ENEMY_WIDTH = 45
ENEMY_HEIGHT = 65

ENEMY_X = 700
ENEMY_Y = GROUND_Y - ENEMY_HEIGHT

ENEMY_SPEED = 100.0

# ----------------------------------------------------------
# Projectile
# ----------------------------------------------------------

PROJECTILE_SIZE = 12
PROJECTILE_SPEED = 700.0

PROJECTILE_DAMAGE = 25.0

# ----------------------------------------------------------
# Gameplay
# ----------------------------------------------------------

PLAYER_HEALTH = 100.0
ENEMY_HEALTH = 100.0

ENEMY_DAMAGE = 10.0

# ----------------------------------------------------------
# Colors
# ----------------------------------------------------------

BACKGROUND_COLOR = (25, 30, 40)
GROUND_COLOR = (70, 70, 80)

PLAYER_COLOR = (50, 150, 255)
ENEMY_COLOR = (220, 60, 60)

PROJECTILE_COLOR = (255, 220, 50)

TEXT_COLOR = (255, 255, 255)

# Waves and timing
TOTAL_WAVES = 5
SPAWN_INTERVAL = 2.0
SHOT_COOLDOWN = 0.3
HIT_COOLDOWN = 1.0

# Health pickup
PICKUP_SIZE = 20
PICKUP_HEAL = 30.0
PICKUP_COLOR = (80, 220, 120)
