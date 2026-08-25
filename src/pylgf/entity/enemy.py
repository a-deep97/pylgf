"""Generic enemy entity for pylgf."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from .character import Character
from ..physics.vector import Vector2


class EnemyState(str, Enum):
    """Common enemy states."""

    IDLE = "idle"
    PATROL = "patrol"
    CHASE = "chase"
    ATTACK = "attack"
    FLEE = "flee"
    STUNNED = "stunned"
    DEAD = "dead"


class Enemy(Character):
    """
    Generic enemy character.

    Enemy provides common functionality used by AI-controlled
    characters without implementing a specific AI system.

    Examples
    --------
    A game can create:

        enemy = Enemy(
            x=300,
            y=200,
            health=100,
        )

    The game/AI system can then control it using:

        enemy.move_left()
        enemy.move_right()
        enemy.jump()
        enemy.chase(player)
        enemy.attack(player)
    """

    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        width: float = 40.0,
        height: float = 60.0,

        # ------------------------------------------------------
        # Character / Physics
        # ------------------------------------------------------

        mass: float = 70.0,
        use_gravity: bool = True,
        physics_enabled: bool = True,

        # ------------------------------------------------------
        # Movement
        # ------------------------------------------------------

        move_speed: float = 150.0,
        jump_force: float = 450.0,

        # ------------------------------------------------------
        # Health
        # ------------------------------------------------------

        health: float = 100.0,

        # ------------------------------------------------------
        # Combat
        # ------------------------------------------------------

        attack_damage: float = 10.0,
        attack_range: float = 50.0,
        attack_cooldown: float = 1.0,

        # ------------------------------------------------------
        # AI
        # ------------------------------------------------------

        detection_range: float = 300.0,
        chase_range: float = 400.0,
        flee_health_percent: float = 0.0,

        # ------------------------------------------------------
        # Identity
        # ------------------------------------------------------

        tag: str = "enemy",
    ) -> None:

        super().__init__(
            x=x,
            y=y,
            width=width,
            height=height,

            mass=mass,
            use_gravity=use_gravity,
            physics_enabled=physics_enabled,

            move_speed=move_speed,
            jump_force=jump_force,

            health=health,

            tag=tag,
        )

        # ======================================================
        # Enemy state
        # ======================================================

        self.enemy_state = EnemyState.IDLE

        # ======================================================
        # Combat
        # ======================================================

        self.attack_damage = float(attack_damage)

        self.attack_range = float(attack_range)

        self.attack_cooldown = max(
            0.0,
            float(attack_cooldown),
        )

        self.attack_timer = 0.0

        # ======================================================
        # AI
        # ======================================================

        self.detection_range = max(
            0.0,
            float(detection_range),
        )

        self.chase_range = max(
            self.detection_range,
            float(chase_range),
        )

        self.flee_health_percent = max(
            0.0,
            min(1.0, float(flee_health_percent)),
        )

        # Current AI target.

        self.target: Optional[Character] = None

        # ======================================================
        # Facing
        # ======================================================

        # -1 = left
        #  1 = right

        self.facing = 1

        # ======================================================
        # Stun
        # ======================================================

        self.stunned = False
        self.stun_timer = 0.0

        # ======================================================
        # Patrol
        # ======================================================

        self.patrol_enabled = False

        self.patrol_left = self.x
        self.patrol_right = self.x

        self.patrol_direction = 1

        # ======================================================
        # Lifecycle
        # ======================================================

        self.spawn_x = self.x
        self.spawn_y = self.y

    # ==========================================================
    # Targeting
    # ==========================================================

    def set_target(
        self,
        target: Character | None,
    ) -> None:
        """
        Set the current enemy target.
        """

        self.target = target

    def clear_target(self) -> None:
        """Remove the current target."""

        self.target = None

    # ==========================================================
    # Distance
    # ==========================================================

    def distance_to(
        self,
        target: Character,
    ) -> float:
        """
        Return distance to another character.
        """

        dx = target.center[0] - self.center[0]
        dy = target.center[1] - self.center[1]

        return (dx * dx + dy * dy) ** 0.5

    def is_in_detection_range(
        self,
        target: Character,
    ) -> bool:
        """Return whether target is within detection range."""

        return (
            self.distance_to(target)
            <= self.detection_range
        )

    def is_in_attack_range(
        self,
        target: Character,
    ) -> bool:
        """Return whether target is within attack range."""

        return (
            self.distance_to(target)
            <= self.attack_range
        )

    # ==========================================================
    # Facing
    # ==========================================================

    def face_left(self) -> None:
        """Face left."""

        self.facing = -1

    def face_right(self) -> None:
        """Face right."""

        self.facing = 1

    def face_target(
        self,
        target: Character,
    ) -> None:
        """Face toward a target."""

        if target.center[0] < self.center[0]:
            self.face_left()
        else:
            self.face_right()

    # ==========================================================
    # Chasing
    # ==========================================================

    def chase(
        self,
        target: Character,
    ) -> None:
        """
        Move toward a target horizontally.

        This is deliberately simple. More advanced AI such as
        pathfinding should live in a dedicated AI system.
        """

        if not target.alive:
            self.stop_horizontal()
            return

        self.set_target(target)

        if target.center[0] < self.center[0]:
            self.move_left()
            self.face_left()
        else:
            self.move_right()
            self.face_right()

        self.enemy_state = EnemyState.CHASE

    def stop_chasing(self) -> None:
        """Stop chasing the current target."""

        self.stop_horizontal()

        if self.enemy_state == EnemyState.CHASE:
            self.enemy_state = EnemyState.IDLE

    # ==========================================================
    # Patrol
    # ==========================================================

    def set_patrol_area(
        self,
        left: float,
        right: float,
    ) -> None:
        """
        Define a horizontal patrol area.
        """

        if left > right:
            left, right = right, left

        self.patrol_left = float(left)
        self.patrol_right = float(right)

        self.patrol_enabled = True

        self.enemy_state = EnemyState.PATROL

    def stop_patrolling(self) -> None:
        """Disable patrol behavior."""

        self.patrol_enabled = False
        self.stop_horizontal()

        if self.enemy_state == EnemyState.PATROL:
            self.enemy_state = EnemyState.IDLE

    def patrol(self) -> None:
        """
        Perform one step of simple horizontal patrol behavior.
        """

        if not self.patrol_enabled:
            return

        if self.x <= self.patrol_left:
            self.patrol_direction = 1

        elif self.x + self.w >= self.patrol_right:
            self.patrol_direction = -1

        if self.patrol_direction > 0:
            self.move_right()
            self.face_right()
        else:
            self.move_left()
            self.face_left()

        self.enemy_state = EnemyState.PATROL

    # ==========================================================
    # Attack
    # ==========================================================

    @property
    def can_attack(self) -> bool:
        """Whether the enemy can attack."""

        return (
            self.alive
            and not self.stunned
            and self.attack_timer <= 0.0
        )

    def attack(
        self,
        target: Character | None = None,
    ) -> bool:
        """
        Attack a target.

        Returns
        -------
        bool
            True if an attack was performed.
        """

        if target is None:
            target = self.target

        if target is None:
            return False

        if not target.alive:
            return False

        if not self.can_attack:
            return False

        if not self.is_in_attack_range(target):
            return False

        self.face_target(target)

        target.take_damage(
            self.attack_damage
        )

        self.attack_timer = self.attack_cooldown

        self.enemy_state = EnemyState.ATTACK

        return True

    # ==========================================================
    # Stun
    # ==========================================================

    def stun(
        self,
        duration: float,
    ) -> None:
        """
        Stun the enemy for a period of time.
        """

        if duration <= 0:
            return

        self.stunned = True
        self.stun_timer = max(
            self.stun_timer,
            float(duration),
        )

        self.stop()

        self.enemy_state = EnemyState.STUNNED

    def clear_stun(self) -> None:
        """Immediately remove stun."""

        self.stunned = False
        self.stun_timer = 0.0

        if self.alive:
            self.enemy_state = EnemyState.IDLE

    # ==========================================================
    # Knockback
    # ==========================================================

    def knockback(
        self,
        force: Vector2,
    ) -> None:
        """
        Apply knockback to the enemy.
        """

        if not self.alive:
            return

        self.apply_force(force)

    # ==========================================================
    # Health
    # ==========================================================

    @property
    def health_percent(self) -> float:
        """Return current health as a value from 0 to 1."""

        if self.max_health <= 0:
            return 0.0

        return self.health / self.max_health

    @property
    def should_flee(self) -> bool:
        """Whether the enemy should flee."""

        if self.flee_health_percent <= 0:
            return False

        return (
            self.health_percent
            <= self.flee_health_percent
        )

    def flee_from(
        self,
        target: Character,
    ) -> None:
        """Move away from a target."""

        if not target.alive:
            return

        self.set_target(target)

        if target.center[0] < self.center[0]:
            self.move_right()
            self.face_right()
        else:
            self.move_left()
            self.face_left()

        self.enemy_state = EnemyState.FLEE

    # ==========================================================
    # Death
    # ==========================================================

    def kill(self) -> None:
        """
        Kill the enemy.
        """

        if not self.alive:
            return

        super().kill()

        self.stop()

        self.target = None

        self.enemy_state = EnemyState.DEAD

    # ==========================================================
    # Respawn
    # ==========================================================

    def respawn(
        self,
        x: float | None = None,
        y: float | None = None,
    ) -> None:
        """
        Respawn the enemy.

        If position isn't supplied, the original spawn
        position is used.
        """

        if x is None:
            x = self.spawn_x

        if y is None:
            y = self.spawn_y

        self.x = float(x)
        self.y = float(y)

        self.health = self.max_health

        self.alive = True

        self.stunned = False
        self.stun_timer = 0.0

        self.attack_timer = 0.0

        self.enemy_state = EnemyState.IDLE

        self.target = None

        self.reset_physics()

    # ==========================================================
    # Update
    # ==========================================================

    def update(
        self,
        dt: float,
    ) -> None:
        """
        Update enemy timers.

        Actual AI decisions should normally be made by an
        external AI system or by a subclass.
        """

        if dt <= 0:
            return

        if not self.alive:
            return

        # ------------------------------------------------------
        # Attack cooldown
        # ------------------------------------------------------

        if self.attack_timer > 0:
            self.attack_timer = max(
                0.0,
                self.attack_timer - dt,
            )

        # ------------------------------------------------------
        # Stun
        # ------------------------------------------------------

        if self.stunned:

            self.stun_timer = max(
                0.0,
                self.stun_timer - dt,
            )

            if self.stun_timer <= 0:
                self.clear_stun()

    # ==========================================================
    # AI convenience
    # ==========================================================

    def update_ai(
        self,
        dt: float,
    ) -> None:
        """
        Perform basic built-in enemy behavior.

        Behavior:

            target in attack range
                -> attack

            target in detection range
                -> chase

            patrol enabled
                -> patrol

            otherwise
                -> idle

        This is intentionally basic and can be overridden.
        """

        self.update(dt)

        if not self.alive or self.stunned:
            return

        if self.target is not None:

            if not self.target.alive:
                self.clear_target()

            elif self.should_flee:
                self.flee_from(self.target)
                return

            elif self.is_in_attack_range(self.target):
                self.stop_horizontal()
                self.attack(self.target)
                return

            elif self.is_in_detection_range(self.target):
                self.chase(self.target)
                return

        if self.patrol_enabled:
            self.patrol()
            return

        self.stop_horizontal()

        self.enemy_state = EnemyState.IDLE