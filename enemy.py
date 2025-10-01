# enemy.py
"""
Defines all enemy and traffic classes (Cars, Drones, Cops).
"""
import arcade
import math
import random
from settings import *
from enum import Enum, auto

class Car(arcade.Sprite):
    """ A simple traffic car that moves in a straight line. """
    def __init__(self, x, y, direction):
        super().__init__()
        self.texture = arcade.make_soft_square_texture(random.randint(50, 80), COLOR_ENEMY_CAR, outer_alpha=255)
        self.center_x = x
        self.center_y = y
        self.angle = direction # 0=up, 90=left, 180=down, 270=right
        self.speed = CAR_SPEED

    def update(self):
        self.center_x += -math.sin(math.radians(self.angle)) * self.speed
        self.center_y += math.cos(math.radians(self.angle)) * self.speed
        
        # Simple despawn logic
        if self.center_x < -100 or self.center_x > CITY_GRID_SIZE + 100 or \
           self.center_y < -100 or self.center_y > CITY_GRID_SIZE + 100:
            self.remove_from_sprite_lists()

class Drone(arcade.Sprite):
    """ A drone that homes in on the player. """
    def __init__(self, x, y, target_sprite: arcade.Sprite):
        super().__init__()
        self.texture = arcade.make_soft_circle_texture(30, COLOR_ENEMY_DRONE, outer_alpha=255)
        self.center_x = x
        self.center_y = y
        self.target = target_sprite
        self.speed = DRONE_SPEED

    def update(self):
        # Homing logic
        start_x = self.center_x
        start_y = self.center_y
        
        dest_x = self.target.center_x
        dest_y = self.target.center_y

        x_diff = dest_x - start_x
        y_diff = dest_y - start_y
        angle = math.atan2(y_diff, x_diff)

        self.change_x = math.cos(angle) * self.speed
        self.change_y = math.sin(angle) * self.speed

        self.center_x += self.change_x
        self.center_y += self.change_y

class Cop(arcade.Sprite):
    """
    A police vehicle with two states: patrolling and chasing.
    """
    class State(Enum):
        PATROLLING = auto()
        CHASING = auto()

    def __init__(self, x, y, patrol_points: list, wall_list: arcade.SpriteList):
        super().__init__()
        # Use a triangle shape
        points = ((-15, -25), (0, 30), (15, -25), (-15, -25))
        self.texture = arcade.create_texture_from_points(points, COLOR_ENEMY_COP)
        self.center_x = x
        self.center_y = y
        
        self.state = self.State.PATROLLING
        self.patrol_points = patrol_points
        self.current_patrol_point_index = 0
        self.target_sprite = None # Set when chasing
        self.wall_list = wall_list

    def update(self):
        if self.state == self.State.PATROLLING:
            self.patrol()
        elif self.state == self.State.CHASING:
            self.chase()

    def detect_player(self, player_sprite: arcade.Sprite):
        """ Checks if the cop can see the player. """
        if self.state == self.State.CHASING:
            return # Already chasing

        dist_to_player = arcade.get_distance_between_sprites(self, player_sprite)
        if dist_to_player < COP_SIGHT_RANGE:
            # Check line of sight
            if arcade.has_line_of_sight(self.position, player_sprite.position, self.wall_list):
                self.state = self.State.CHASING
                self.target_sprite = player_sprite
                arcade.play_sound(arcade.load_sound(SOUND_DRONE_ALERT), 0.3)

    def patrol(self):
        """ Move between a set of patrol points. """
        target_point = self.patrol_points[self.current_patrol_point_index]
        self._move_towards(target_point, COP_PATROL_SPEED)

        # If close to the target point, switch to the next one
        if arcade.get_distance(self.center_x, self.center_y, target_point[0], target_point[1]) < 50:
            self.current_patrol_point_index = (self.current_patrol_point_index + 1) % len(self.patrol_points)

    def chase(self):
        """ Chase the target sprite. """
        if not self.target_sprite or arcade.get_distance_between_sprites(self, self.target_sprite) > COP_SIGHT_RANGE * 1.5:
            # Player escaped
            self.state = self.State.PATROLLING
            self.target_sprite = None
            return
        
        self._move_towards(self.target_sprite.position, COP_CHASE_SPEED)

    def _move_towards(self, target_position: tuple, speed: float):
        """ A helper function to handle movement and rotation. """
        start_x, start_y = self.position
        dest_x, dest_y = target_position

        x_diff = dest_x - start_x
        y_diff = dest_y - start_y
        target_angle_rad = math.atan2(y_diff, x_diff)
        target_angle_deg = math.degrees(target_angle_rad) - 90 # Adjust for sprite orientation

        # Smoothly rotate towards the target
        self.angle = arcade.utils.lerp_angle(self.angle, target_angle_deg, 0.1)

        self.change_x = math.cos(target_angle_rad) * speed
        self.change_y = math.sin(target_angle_rad) * speed

        self.center_x += self.change_x
        self.center_y += self.change_y