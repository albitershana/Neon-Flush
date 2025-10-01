# player.py
"""
Defines the Player sprite class, its physics, and abilities.
"""
import arcade
import math
from settings import *
from game_manager import GameManager

class Player(arcade.Sprite):
    """
    The player's bike. Handles movement, health, and special abilities.
    """
    def __init__(self, game_manager: 'GameManager'):
        super().__init__()

        # --- Attributes from GameManager ---
        self.game_manager = game_manager
        self.max_speed = self.game_manager.base_max_speed
        self.acceleration = self.game_manager.base_acceleration
        self.health = self.game_manager.base_health
        self.max_health = self.game_manager.base_health

        # --- Graphics ---
        # Using a triangle to represent a bike/ship shape
        points = ((-15, -20), (0, 25), (15, -20), (-15, -20))
        self.texture = arcade.create_texture_from_points(points, COLOR_PLAYER)
        self.scale = PLAYER_SCALE

        # --- Position & Movement ---
        self.center_x = PLAYER_START_X
        self.center_y = PLAYER_START_Y
        self.speed = 0.0
        self.angle = 0.0
        self.turn_speed = PLAYER_TURN_SPEED
        self.friction = PLAYER_FRICTION

        # --- Input State ---
        self.is_accelerating = False
        self.is_reversing = False
        self.is_turning_left = False
        self.is_turning_right = False

        # --- Boost Ability ---
        self.is_boosting = False
        self.boost_timer = 0.0
        self.boost_cooldown = 0.0

        # --- Package Effects ---
        self.movement_modifier = 1.0 # For 'Heavy' package

    def on_key_press(self, key: int, modifiers: int):
        """ Handle key presses for movement and abilities. """
        if key in (arcade.key.W, arcade.key.UP):
            self.is_accelerating = True
        elif key in (arcade.key.S, arcade.key.DOWN):
            self.is_reversing = True
        elif key in (arcade.key.A, arcade.key.LEFT):
            self.is_turning_left = True
        elif key in (arcade.key.D, arcade.key.RIGHT):
            self.is_turning_right = True
        elif key == arcade.key.SPACE:
            self.activate_boost()

    def on_key_release(self, key: int, modifiers: int):
        """ Handle key releases. """
        if key in (arcade.key.W, arcade.key.UP):
            self.is_accelerating = False
        elif key in (arcade.key.S, arcade.key.DOWN):
            self.is_reversing = False
        elif key in (arcade.key.A, arcade.key.LEFT):
            self.is_turning_left = False
        elif key in (arcade.key.D, arcade.key.RIGHT):
            self.is_turning_right = False

    def activate_boost(self):
        """ Trigger the boost if it's off cooldown. """
        if self.boost_cooldown <= 0:
            self.is_boosting = True
            self.boost_timer = PLAYER_BOOST_DURATION
            self.boost_cooldown = PLAYER_BOOST_COOLDOWN
            arcade.play_sound(arcade.load_sound(SOUND_BOOST), 0.5)

    def take_damage(self, amount: int):
        """ Reduces player health and handles death. """
        self.health -= amount
        if self.health <= 0:
            self.health = 0
            self.kill() # Removes sprite from all lists
            # The GameView will detect this and trigger game over

    def update(self, delta_time: float):
        """
        Main update loop for the player.
        Handles turning, acceleration, friction, and abilities.
        """
        # --- Update Timers ---
        if self.boost_timer > 0:
            self.boost_timer -= delta_time
            if self.boost_timer <= 0:
                self.is_boosting = False
        if self.boost_cooldown > 0:
            self.boost_cooldown -= delta_time

        # --- Turning ---
        turn_direction = 0
        if self.is_turning_left:
            turn_direction += 1
        if self.is_turning_right:
            turn_direction -= 1
        
        # Only turn when moving
        if self.speed > 0.1:
            self.angle += turn_direction * self.turn_speed

        # --- Acceleration & Speed ---
        current_max_speed = self.max_speed * self.movement_modifier
        if self.is_boosting:
            current_max_speed *= PLAYER_BOOST_SPEED_MULTIPLIER

        if self.is_accelerating:
            self.speed += self.acceleration
        elif self.is_reversing:
            self.speed -= self.acceleration * 0.5 # Slower reverse
        else:
            # Apply friction
            if self.speed > 0:
                self.speed -= self.friction
                if self.speed < 0:
                    self.speed = 0
            elif self.speed < 0:
                self.speed += self.friction
                if self.speed > 0:
                    self.speed = 0

        # Clamp speed to max/min
        self.speed = max(-current_max_speed * 0.5, min(self.speed, current_max_speed))

        # --- Update Velocity based on Angle and Speed ---
        self.change_x = -math.sin(math.radians(self.angle)) * self.speed
        self.change_y = math.cos(math.radians(self.angle)) * self.speed

        # --- Call Parent Update ---
        self.center_x += self.change_x
        self.center_y += self.change_y

        # --- Boundary Check ---
        # Keep player within the city grid
        self.center_x = arcade.clamp(self.center_x, 0, CITY_GRID_SIZE)
        self.center_y = arcade.clamp(self.center_y, 0, CITY_GRID_SIZE)