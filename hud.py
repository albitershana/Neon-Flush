# hud.py
"""
Handles drawing the Heads-Up Display (HUD) for the game.
"""
from __future__ import annotations 
import arcade
from settings import *
from game_manager import GameManager
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from main import GameView

class HUD:
    """
    A class for drawing the game's HUD elements like score, timer, and health.
    """
    def __init__(self, game_manager: 'GameManager'):
        self.game_manager = game_manager

    def draw(self, player_health: int, player_max_health: int, boost_cooldown: float):
        """
        Draws all HUD elements. Call this in the main on_draw method.
        """
        # --- Draw Score and Packages ---
        score_text = f"SCORE: {self.game_manager.score}"
        arcade.draw_text(score_text, 20, SCREEN_HEIGHT - 40, COLOR_SCORE, 24, font_name="Kenney Future")

        packages_text = f"PACKAGES: {self.game_manager.packages_delivered}"
        arcade.draw_text(packages_text, 20, SCREEN_HEIGHT - 70, COLOR_HUD_TEXT, 18, font_name="Kenney Future")

        # --- Draw Timer ---
        timer_val = max(0, self.game_manager.timer)
        minutes = int(timer_val) // 60
        seconds = int(timer_val) % 60
        timer_text = f"{minutes:02d}:{seconds:02d}"

        timer_color = COLOR_TIMER_NORMAL
        if timer_val < STARTING_TIMER / 4:
            timer_color = COLOR_TIMER_CRITICAL
        elif timer_val < STARTING_TIMER / 2:
            timer_color = COLOR_TIMER_WARNING

        arcade.draw_text(timer_text, SCREEN_WIDTH / 2, SCREEN_HEIGHT - 60, timer_color, 48, anchor_x="center", font_name="Kenney Future")
        
        # --- Draw Health Bar ---
        health_bar_width = 300
        health_bar_height = 25
        health_bar_x = SCREEN_WIDTH - health_bar_width - 20
        health_bar_y = SCREEN_HEIGHT - 45
        
        # Background
        arcade.draw_rectangle_filled(health_bar_x + health_bar_width / 2, health_bar_y, health_bar_width, health_bar_height, COLOR_HUD_BACKGROUND)
        
        # Health
        health_width = health_bar_width * (player_health / player_max_health)
        health_percent = player_health / player_max_health
        
        health_color = COLOR_HEALTH_BAR_FULL
        if health_percent < 0.25:
            health_color = COLOR_HEALTH_BAR_LOW
        elif health_percent < 0.6:
            health_color = COLOR_HEALTH_BAR_HALF
        
        if health_width > 0:
            arcade.draw_rectangle_filled(health_bar_x + health_width / 2, health_bar_y, health_width, health_bar_height, health_color)

        # --- Draw Boost Meter ---
        boost_bar_y = SCREEN_HEIGHT - 80
        boost_ready = boost_cooldown <= 0
        boost_color = COLOR_BOOST_READY if boost_ready else COLOR_BOOST_COOLDOWN
        
        boost_text = "BOOST READY" if boost_ready else f"BOOST: {boost_cooldown:.1f}s"
        arcade.draw_text(boost_text, SCREEN_WIDTH - 20, boost_bar_y, boost_color, 18, anchor_x="right", font_name="Kenney Future")# hud.py
"""
Handles drawing the Heads-Up Display (HUD) for the game.
"""
import arcade
from settings import *

class HUD:
    """
    A class for drawing the game's HUD elements like score, timer, and health.
    """
    def __init__(self, game_manager: 'GameManager'):
        self.game_manager = game_manager

    def draw(self, player_health: int, player_max_health: int, boost_cooldown: float):
        """
        Draws all HUD elements. Call this in the main on_draw method.
        """
        # --- Draw Score and Packages ---
        score_text = f"SCORE: {self.game_manager.score}"
        arcade.draw_text(score_text, 20, SCREEN_HEIGHT - 40, COLOR_SCORE, 24, font_name="Kenney Future")

        packages_text = f"PACKAGES: {self.game_manager.packages_delivered}"
        arcade.draw_text(packages_text, 20, SCREEN_HEIGHT - 70, COLOR_HUD_TEXT, 18, font_name="Kenney Future")

        # --- Draw Timer ---
        timer_val = max(0, self.game_manager.timer)
        minutes = int(timer_val) // 60
        seconds = int(timer_val) % 60
        timer_text = f"{minutes:02d}:{seconds:02d}"

        timer_color = COLOR_TIMER_NORMAL
        if timer_val < STARTING_TIMER / 4:
            timer_color = COLOR_TIMER_CRITICAL
        elif timer_val < STARTING_TIMER / 2:
            timer_color = COLOR_TIMER_WARNING

        arcade.draw_text(timer_text, SCREEN_WIDTH / 2, SCREEN_HEIGHT - 60, timer_color, 48, anchor_x="center", font_name="Kenney Future")
        
        # --- Draw Health Bar ---
        health_bar_width = 300
        health_bar_height = 25
        health_bar_x = SCREEN_WIDTH - health_bar_width - 20
        health_bar_y = SCREEN_HEIGHT - 45
        
        # Background
        arcade.draw_rectangle_filled(health_bar_x + health_bar_width / 2, health_bar_y, health_bar_width, health_bar_height, COLOR_HUD_BACKGROUND)
        
        # Health
        health_width = health_bar_width * (player_health / player_max_health)
        health_percent = player_health / player_max_health
        
        health_color = COLOR_HEALTH_BAR_FULL
        if health_percent < 0.25:
            health_color = COLOR_HEALTH_BAR_LOW
        elif health_percent < 0.6:
            health_color = COLOR_HEALTH_BAR_HALF
        
        if health_width > 0:
            arcade.draw_rectangle_filled(health_bar_x + health_width / 2, health_bar_y, health_width, health_bar_height, health_color)

        # --- Draw Boost Meter ---
        boost_bar_y = SCREEN_HEIGHT - 80
        boost_ready = boost_cooldown <= 0
        boost_color = COLOR_BOOST_READY if boost_ready else COLOR_BOOST_COOLDOWN
        
        boost_text = "BOOST READY" if boost_ready else f"BOOST: {boost_cooldown:.1f}s"
        arcade.draw_text(boost_text, SCREEN_WIDTH - 20, boost_bar_y, boost_color, 18, anchor_x="right", font_name="Kenney Future")