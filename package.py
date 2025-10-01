# package.py
"""
Defines the Package class and its different types with unique effects.
"""
import arcade
import random
from enum import Enum, auto
from settings import *
from game_manager import GameManager
class PackageType(Enum):
    NORMAL = auto()
    EXPLOSIVE = auto()
    DRONE_BAIT = auto()
    HEAVY = auto()
    JAMMER = auto()

class Package(arcade.Sprite):
    """
    Base class for a collectible package.
    """
    def __init__(self, package_type: PackageType, center_x: int, center_y: int):
        super().__init__()
        self.package_type = package_type
        self.center_x = center_x
        self.center_y = center_y

        # Common properties
        self.scale = 0.8
        self._setup_visuals()

    def _setup_visuals(self):
        """ Sets the color and shape based on the package type. """
        color = PACKAGE_COLOR_NORMAL
        if self.package_type == PackageType.EXPLOSIVE:
            color = PACKAGE_COLOR_EXPLOSIVE
        elif self.package_type == PackageType.DRONE_BAIT:
            color = PACKAGE_COLOR_DRONEBAIT
        elif self.package_type == PackageType.HEAVY:
            color = PACKAGE_COLOR_HEAVY
        elif self.package_type == PackageType.JAMMER:
            color = PACKAGE_COLOR_JAMMER
        
        # Use a soft circle as a placeholder graphic
        self.texture = arcade.make_soft_circle_texture(60, color, outer_alpha=255)

    def on_collect(self, game_view: 'GameView'):
        """
        This method is called when the player collects the package.
        It applies the package's specific effect.
        Base implementation handles score and time.
        """
        print(f"Collected {self.package_type.name} package.")
        arcade.play_sound(arcade.load_sound(SOUND_PICKUP))
        
        game_view.game_manager.add_score(SCORE_PER_PACKAGE)
        game_view.game_manager.add_time(TIME_PER_PACKAGE)
        game_view.game_manager.packages_delivered += 1

        self.remove_from_sprite_lists()

# --- Specific Package Subclasses ---

class ExplosivePackage(Package):
    def __init__(self, center_x, center_y):
        super().__init__(PackageType.EXPLOSIVE, center_x, center_y)
        self.detonation_time = 8.0 # seconds to deliver

    def on_collect(self, game_view: 'GameView'):
        # This package subtracts time instead of adding it, creating urgency
        game_view.game_manager.add_score(SCORE_PER_PACKAGE * 2) # Higher risk, higher reward
        game_view.game_manager.add_time(-self.detonation_time) 
        game_view.game_manager.packages_delivered += 1
        self.remove_from_sprite_lists()
        # In a more complex game, you'd add a status effect to the player here

class DroneBaitPackage(Package):
    def on_collect(self, game_view: 'GameView'):
        super().on_collect(game_view)
        # Call a method in the game view to spawn drones near the player
        game_view.spawn_drones(count=3, near_sprite=game_view.player_sprite)

class HeavyPackage(Package):
    def on_collect(self, game_view: 'GameView'):
        super().on_collect(game_view)
        # Apply a temporary effect to the player
        game_view.player_sprite.movement_modifier = 0.6
        # The game view will need logic to reset this after a time

class JammerPackage(Package):
    def on_collect(self, game_view: 'GameView'):
        super().on_collect(game_view)
        # Activate a shader in the game view
        game_view.activate_jammer_effect(duration=10.0)

def create_random_package(center_x, center_y) -> Package:
    """ Factory function to create a random type of package. """
    pkg_type = random.choices(
        list(PackageType), 
        weights=[0.6, 0.1, 0.1, 0.1, 0.1], # Normal is most common
        k=1
    )[0]

    if pkg_type == PackageType.EXPLOSIVE:
        return ExplosivePackage(center_x, center_y)
    if pkg_type == PackageType.DRONE_BAIT:
        return DroneBaitPackage(center_x, center_y)
    if pkg_type == PackageType.HEAVY:
        return HeavyPackage(center_x, center_y)
    if pkg_type == PackageType.JAMMER:
        return JammerPackage(center_x, center_y)
    
    # Default to Normal
    return Package(PackageType.NORMAL, center_x, center_y)