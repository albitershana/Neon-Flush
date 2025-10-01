# game_manager.py
"""
Game State Manager for Neon Flux.
Handles game states, player progression, upgrades, and scoring.
This class persists across different game views.
"""
from enum import Enum, auto
from settings import *

class GameState(Enum):
    """ Enum for different game states. """
    MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()
    UPGRADE_SHOP = auto()

class GameManager:
    """
    Manages the overall game state, player data, and progression.
    """
    def __init__(self):
        self.state = GameState.MENU
        
        # --- Player Progression Data ---
        self.total_credits = 0

        # --- In-Run Data ---
        self.score = 0
        self.timer = STARTING_TIMER
        self.packages_delivered = 0
        self.run_credits = 0

        # --- Upgradeable Player Stats ---
        # These are the base values that get modified by the upgrade shop
        self.base_max_speed = PLAYER_MAX_SPEED
        self.base_acceleration = PLAYER_ACCELERATION
        self.base_health = PLAYER_BASE_HEALTH
        self.stealth_level = 0 # Reduces drone detection range

    def reset_run(self):
        """ Resets the state for the start of a new run. """
        self.score = 0
        self.timer = STARTING_TIMER
        self.packages_delivered = 0
        self.run_credits = 0

    def add_score(self, amount: int):
        """ Adds to the score and calculates credits earned during the run. """
        self.score += amount
        self.run_credits = int(self.score * CREDITS_PER_SCORE_POINT)

    def add_time(self, amount: float):
        """ Adds time to the timer. """
        self.timer += amount

    def end_run(self):
        """ Finalizes the run, adding earned credits to the total. """
        self.total_credits += self.run_credits
        self.state = GameState.GAME_OVER

    # --- Upgrade Logic ---
    def get_upgrade_cost(self, upgrade_name: str) -> int:
        """ Returns the cost of the next level for a given upgrade. """
        # This can be made more complex (e.g., exponential cost)
        if upgrade_name == "speed":
            return 100 + int((self.base_max_speed - PLAYER_MAX_SPEED) * 50)
        if upgrade_name == "acceleration":
            return 150 + int((self.base_acceleration - PLAYER_ACCELERATION) * 200)
        if upgrade_name == "health":
            return 80 + int((self.base_health - PLAYER_BASE_HEALTH) * 1.5)
        return 9999 # Should not happen

    def purchase_upgrade(self, upgrade_name: str) -> bool:
        """ Attempts to purchase an upgrade. Returns True on success. """
        cost = self.get_upgrade_cost(upgrade_name)
        if self.total_credits >= cost:
            self.total_credits -= cost
            if upgrade_name == "speed":
                self.base_max_speed += 0.5
            elif upgrade_name == "acceleration":
                self.base_acceleration += 0.1
            elif upgrade_name == "health":
                self.base_health += 20
            return True
        return False