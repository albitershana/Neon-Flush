# settings.py
"""
Global constants and configuration settings for the Neon Flux game.
This file centralizes all tweakable parameters for easy management.
"""
from typing import Final
import arcade

# --- Screen & Window Constants ---
SCREEN_WIDTH: Final[int] = 1600
SCREEN_HEIGHT: Final[int] = 900
SCREEN_TITLE: Final[str] = "Neon Flux"
FULLSCREEN: Final[bool] = False
RESIZABLE: Final[bool] = True

# --- Game Logic Constants ---
FPS: Final[int] = 60
STARTING_TIMER: Final[float] = 60.0  # seconds
SCORE_PER_PACKAGE: Final[int] = 100
TIME_PER_PACKAGE: Final[float] = 10.0
CREDITS_PER_SCORE_POINT: Final[float] = 0.1 # Player earns 1 credit for every 10 score points

# --- Physics Constants ---
PLAYER_ACCELERATION: Final[float] = 0.8
PLAYER_FRICTION: Final[float] = 0.08
PLAYER_MAX_SPEED: Final[float] = 8.0
PLAYER_TURN_SPEED: Final[float] = 4.0

# --- Player Constants ---
PLAYER_START_X: Final[float] = SCREEN_WIDTH / 2
PLAYER_START_Y: Final[float] = SCREEN_HEIGHT / 2
PLAYER_SCALE: Final[float] = 0.7
PLAYER_BASE_HEALTH: Final[int] = 100
PLAYER_COLLISION_DAMAGE: Final[int] = 10 # Damage from hitting cars/walls
PLAYER_BOOST_SPEED_MULTIPLIER: Final[float] = 2.5
PLAYER_BOOST_DURATION: Final[float] = 0.2 # seconds
PLAYER_BOOST_COOLDOWN: Final[float] = 2.0 # seconds

# --- Enemy Constants ---
CAR_SPEED: Final[float] = 3.5
DRONE_SPEED: Final[float] = 4.0
DRONE_CHASE_RADIUS: Final[float] = 500.0
COP_PATROL_SPEED: Final[float] = 2.5
COP_CHASE_SPEED: Final[float] = 6.0
COP_SIGHT_RANGE: Final[float] = 600.0
COP_SIGHT_ANGLE: Final[float] = 60.0 # degrees

# --- Map Generation ---
CITY_GRID_SIZE: Final[int] = 4000 # The total size of the game world (width and height)
BUILDING_COUNT: Final[int] = 150
MIN_BUILDING_SIZE: Final[int] = 100
MAX_BUILDING_SIZE: Final[int] = 400

# --- Color Palette (Cyberpunk Neon) ---
COLOR_BACKGROUND: Final[arcade.color.Color] = arcade.csscolor.BLACK
COLOR_PLAYER: Final[arcade.color.Color] = arcade.csscolor.CYAN
COLOR_PLAYER_TRAIL: Final[arcade.color.Color] = (64, 224, 208, 150) # Transparent cyan
COLOR_WALLS: Final[arcade.color.Color] = arcade.csscolor.DARK_BLUE
COLOR_WALL_OUTLINE: Final[arcade.color.Color] = arcade.csscolor.BLUE_VIOLET
COLOR_ENEMY_CAR: Final[arcade.color.Color] = arcade.csscolor.YELLOW
COLOR_ENEMY_DRONE: Final[arcade.color.Color] = arcade.csscolor.ORANGE_RED
COLOR_ENEMY_COP: Final[arcade.color.Color] = arcade.csscolor.RED

# --- HUD & UI Colors ---
COLOR_HUD_BACKGROUND: Final[arcade.color.Color] = (20, 20, 20, 150)
COLOR_HUD_TEXT: Final[arcade.color.Color] = arcade.csscolor.WHITE
COLOR_SCORE: Final[arcade.color.Color] = arcade.csscolor.CYAN
COLOR_TIMER_NORMAL: Final[arcade.color.Color] = arcade.csscolor.LIGHT_GREEN
COLOR_TIMER_WARNING: Final[arcade.color.Color] = arcade.csscolor.YELLOW
COLOR_TIMER_CRITICAL: Final[arcade.color.Color] = arcade.csscolor.RED
COLOR_HEALTH_BAR_FULL: Final[arcade.color.Color] = arcade.csscolor.LIME_GREEN
COLOR_HEALTH_BAR_HALF: Final[arcade.color.Color] = arcade.csscolor.GOLD
COLOR_HEALTH_BAR_LOW: Final[arcade.color.Color] = arcade.csscolor.CRIMSON
COLOR_BOOST_READY: Final[arcade.color.Color] = arcade.csscolor.DEEP_SKY_BLUE
COLOR_BOOST_COOLDOWN: Final[arcade.color.Color] = arcade.csscolor.SLATE_GRAY

# --- Package Colors ---
PACKAGE_COLOR_NORMAL: Final[arcade.color.Color] = arcade.csscolor.LIME
PACKAGE_COLOR_EXPLOSIVE: Final[arcade.color.Color] = arcade.csscolor.ORANGE_RED
PACKAGE_COLOR_DRONEBAIT: Final[arcade.color.Color] = arcade.csscolor.MAGENTA
PACKAGE_COLOR_HEAVY: Final[arcade.color.Color] = arcade.csscolor.SLATE_GRAY
PACKAGE_COLOR_JAMMER: Final[arcade.color.Color] = arcade.csscolor.PURPLE

# --- Asset Paths (replace with actual filenames when you have them) ---
# Example: SOUND_MUSIC = ":resources:music/synthwave.mp3"
SOUND_MUSIC = None
SOUND_PICKUP = ":resources:sounds/coin5.wav"
SOUND_CRASH = ":resources:sounds/hit4.wav"
SOUND_EXPLOSION = ":resources:sounds/explosion2.wav"
SOUND_BOOST = ":resources:sounds/upgrade4.wav"
SOUND_GAMEOVER = ":resources:sounds/gameover3.wav"
SOUND_DRONE_ALERT = ":resources:sounds/laser4.wav"