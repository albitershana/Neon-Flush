# camera.py
"""
Custom camera class for smooth following and screen shake effects.
"""
import arcade
import random
from settings import *

class GameCamera(arcade.Camera):
    """
    Custom camera that smoothly follows the player and can shake.
    """
    def __init__(self, width, height):
        super().__init__(width, height)
        self.shake_intensity = 0.0
        self.shake_duration = 0.0
        self.damping = 0.1  # How quickly the camera catches up to the target

    def follow_sprite(self, sprite: arcade.Sprite):
        """
        Smoothly follow a target sprite.
        This should be called in the on_update method of the game view.
        """
        target_x = sprite.center_x - self.viewport_width / 2
        target_y = sprite.center_y - self.viewport_height / 2

        # Use linear interpolation (lerp) for smooth movement
        new_pos_x = self.position.x + (target_x - self.position.x) * self.damping
        new_pos_y = self.position.y + (target_y - self.position.y) * self.damping
        
        position = (new_pos_x, new_pos_y)
        self.move_to(position, 1.0)

    def update_shake(self, delta_time: float):
        """
        Updates the screen shake effect.
        Must be called every frame in on_update.
        """
        if self.shake_duration > 0:
            self.shake_duration -= delta_time
            dx = random.uniform(-self.shake_intensity, self.shake_intensity)
            dy = random.uniform(-self.shake_intensity, self.shake_intensity)
            
            # Temporarily move the camera's focus point
            self.position = (self.position.x + dx, self.position.y + dy)

            if self.shake_duration <= 0:
                self.shake_intensity = 0.0

    def trigger_shake(self, intensity: float, duration: float):
        """
        Starts a screen shake effect.
        :param intensity: Maximum pixel displacement.
        :param duration: How long the shake should last in seconds.
        """
        self.shake_intensity = intensity
        self.shake_duration = duration