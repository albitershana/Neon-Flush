# main.py
"""
Main entry point for the Neon Flux game.
Manages the window, game views, and the main game loop.
"""
import arcade
import random
import time

from settings import *
from game_manager import GameManager, GameState
from camera import GameCamera
from player import Player
from hud import HUD
from package import Package, create_random_package
from enemy import Car, Drone, Cop

class MenuView(arcade.View):
    """ View for the main menu. """
    def on_show_view(self):
        arcade.set_background_color(COLOR_BACKGROUND)

    def on_draw(self):
        self.clear()
        arcade.draw_text("NEON FLUX", self.window.width / 2, self.window.height / 2 + 100,
                         arcade.color.CYAN, font_size=80, anchor_x="center", font_name="Kenney Future")
        arcade.draw_text("Click to Start", self.window.width / 2, self.window.height / 2 - 50,
                         arcade.color.WHITE, font_size=30, anchor_x="center", font_name="Kenney Pixel")

    def on_mouse_press(self, _x, _y, _button, _modifiers):
        self.window.game_manager.reset_run()
        game_view = GameView()
        game_view.setup()
        self.window.show_view(game_view)

class GameView(arcade.View):
    """ Main game view where the action happens. """
    def __init__(self):
        super().__init__()
        self.game_manager = self.window.game_manager
        
        # --- Sprite Lists ---
        self.player_list: arcade.SpriteList = None
        self.wall_list: arcade.SpriteList = None
        self.package_list: arcade.SpriteList = None
        self.enemy_list: arcade.SpriteList = None
        self.all_sprites: arcade.SpriteList = None # For physics engine

        # --- Core Components ---
        self.player_sprite: Player = None
        self.camera: GameCamera = None
        self.gui_camera: arcade.Camera = None
        self.hud: HUD = None
        self.physics_engine: arcade.PhysicsEngineSimple = None

        # --- Game State ---
        self.last_car_spawn_time = 0.0
        self.car_spawn_interval = 1.0
        
        # --- Package Effects Timers ---
        self.heavy_package_timer = 0.0
        self.jammer_effect_timer = 0.0

    def setup(self):
        """ Set up the game world for a new run. """
        self.game_manager.state = GameState.PLAYING

        # --- Initialize Cameras ---
        self.camera = GameCamera(self.window.width, self.window.height)
        self.gui_camera = arcade.Camera(self.window.width, self.window.height)
        
        # --- Initialize Sprite Lists ---
        self.player_list = arcade.SpriteList()
        self.wall_list = arcade.SpriteList()
        self.package_list = arcade.SpriteList()
        self.enemy_list = arcade.SpriteList()
        self.all_sprites = arcade.SpriteList()

        # --- Initialize Player ---
        self.player_sprite = Player(self.game_manager)
        self.player_list.append(self.player_sprite)
        self.all_sprites.append(self.player_sprite)

        # --- Initialize HUD ---
        self.hud = HUD(self.game_manager)

        # --- Procedural City Generation ---
        self._generate_city()
        
        # --- Spawn Initial Package ---
        self.spawn_package()

        # --- Spawn Cops ---
        self.spawn_cops(2)

        # --- Setup Physics ---
        # Using simple physics for sprite-wall collision
        self.physics_engine = arcade.PhysicsEngineSimple(self.player_sprite, self.wall_list)
        
    def _generate_city(self):
        """ Create random buildings to form the city layout. """
        for _ in range(BUILDING_COUNT):
            width = random.randint(MIN_BUILDING_SIZE, MAX_BUILDING_SIZE)
            height = random.randint(MIN_BUILDING_SIZE, MAX_BUILDING_SIZE)
            x = random.randint(0, CITY_GRID_SIZE)
            y = random.randint(0, CITY_GRID_SIZE)
            
            # Avoid spawning buildings too close to the player's start
            if abs(x - PLAYER_START_X) < 300 and abs(y - PLAYER_START_Y) < 300:
                continue

            wall = arcade.SpriteSolidColor(width, height, COLOR_WALLS)
            wall.center_x = x
            wall.center_y = y
            self.wall_list.append(wall)
            self.all_sprites.append(wall)

    def spawn_package(self):
        """ Spawns a new package at a random valid location. """
        while True:
            x = random.randint(50, CITY_GRID_SIZE - 50)
            y = random.randint(50, CITY_GRID_SIZE - 50)
            
            # Ensure package doesn't spawn inside a wall
            test_package = arcade.SpriteSolidColor(1, 1, (0,0,0))
            test_package.center_x = x
            test_package.center_y = y
            if not arcade.check_for_collision_with_list(test_package, self.wall_list):
                package = create_random_package(x, y)
                self.package_list.append(package)
                self.all_sprites.append(package)
                break
    
    def spawn_drones(self, count: int, near_sprite: arcade.Sprite):
        """ Spawns drones near a specific sprite. """
        for _ in range(count):
            x = near_sprite.center_x + random.uniform(-200, 200)
            y = near_sprite.center_y + random.uniform(-200, 200)
            drone = Drone(x, y, self.player_sprite)
            self.enemy_list.append(drone)
            self.all_sprites.append(drone)

    def spawn_cops(self, count: int):
        """ Spawns cops with patrol routes. """
        for _ in range(count):
            patrol_points = []
            for i in range(4): # 4 random points for a patrol route
                px = random.randint(0, CITY_GRID_SIZE)
                py = random.randint(0, CITY_GRID_SIZE)
                patrol_points.append((px, py))
            
            cop = Cop(patrol_points[0][0], patrol_points[0][1], patrol_points, self.wall_list)
            self.enemy_list.append(cop)
            self.all_sprites.append(cop)

    def spawn_traffic(self):
        """ Spawns cars at the edges of the camera view. """
        # Simplified: Spawns cars randomly across the map
        if time.time() - self.last_car_spawn_time > self.car_spawn_interval:
            self.last_car_spawn_time = time.time()
            side = random.randint(1,4)
            if side == 1: # Left
                car = Car(-50, random.randint(0, CITY_GRID_SIZE), 270)
            elif side == 2: # Right
                car = Car(CITY_GRID_SIZE + 50, random.randint(0, CITY_GRID_SIZE), 90)
            elif side == 3: # Bottom
                car = Car(random.randint(0, CITY_GRID_SIZE), -50, 0)
            else: # Top
                car = Car(random.randint(0, CITY_GRID_SIZE), CITY_GRID_SIZE + 50, 180)
            self.enemy_list.append(car)
            self.all_sprites.append(car)

    def on_draw(self):
        self.clear()
        # Activate our game camera
        self.camera.use()
        
        # Draw game world
        self.wall_list.draw()
        self.package_list.draw()
        self.enemy_list.draw()
        self.player_list.draw()

        # Activate GUI camera for HUD elements
        self.gui_camera.use()
        self.hud.draw(self.player_sprite.health, self.player_sprite.max_health, self.player_sprite.boost_cooldown)

    def on_update(self, delta_time: float):
        # --- Update Game State ---
        self.game_manager.timer -= delta_time
        if self.game_manager.timer <= 0 or self.player_sprite.health <= 0:
            self.game_manager.end_run()
            self.window.show_view(GameOverView())
            return

        # --- Update Sprites ---
        self.player_sprite.update(delta_time)
        self.enemy_list.update()
        
        # --- Physics and Collisions ---
        self.physics_engine.update()
        self.handle_collisions()

        # --- AI and Spawning ---
        for enemy in self.enemy_list:
            if isinstance(enemy, Cop):
                enemy.detect_player(self.player_sprite)
        self.spawn_traffic()

        # --- Camera Control ---
        self.camera.follow_sprite(self.player_sprite)
        self.camera.update_shake(delta_time)
        
    def handle_collisions(self):
        """ Manages all collision checking. """
        # Player and Packages
        package_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.package_list)
        for package in package_hit_list:
            package.on_collect(self)
            self.spawn_package()

        # Player and Enemies
        enemy_hit_list = arcade.check_for_collision_with_list(self.player_sprite, self.enemy_list)
        if enemy_hit_list:
            self.player_sprite.take_damage(PLAYER_COLLISION_DAMAGE)
            self.camera.trigger_shake(intensity=5.0, duration=0.3)
            # Simple bounce-back effect
            self.player_sprite.speed = -self.player_sprite.speed * 0.8 
            
            # Remove the specific enemy that was hit
            for enemy in enemy_hit_list:
                if isinstance(enemy, (Car, Drone)):
                    enemy.remove_from_sprite_lists()

    def on_key_press(self, key, modifiers):
        self.player_sprite.on_key_press(key, modifiers)
        if key == arcade.key.ESCAPE:
            self.window.show_view(MenuView())

    def on_key_release(self, key, modifiers):
        self.player_sprite.on_key_release(key, modifiers)

class GameOverView(arcade.View):
    """ View shown when the game is over. """
    def __init__(self):
        super().__init__()
        self.game_manager = self.window.game_manager

    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)

    def on_draw(self):
        self.clear()
        arcade.draw_text("GAME OVER", self.window.width / 2, self.window.height / 2 + 150,
                         arcade.color.RED, font_size=80, anchor_x="center", font_name="Kenney Future")
        
        arcade.draw_text(f"Final Score: {self.game_manager.score}", self.window.width / 2, self.window.height / 2 + 50,
                         arcade.color.CYAN, font_size=30, anchor_x="center", font_name="Kenney Pixel")
        
        arcade.draw_text(f"Credits Earned: {self.game_manager.run_credits}", self.window.width / 2, self.window.height / 2,
                         arcade.color.YELLOW, font_size=30, anchor_x="center", font_name="Kenney Pixel")

        arcade.draw_text("Click to return to Menu", self.window.width / 2, self.window.height / 2 - 100,
                         arcade.color.WHITE, font_size=20, anchor_x="center")
                         
        arcade.draw_text("Press 'U' to visit the Upgrade Shop", self.window.width / 2, self.window.height / 2 - 150,
                         arcade.color.WHITE, font_size=20, anchor_x="center")

    def on_mouse_press(self, _x, _y, _button, _modifiers):
        self.window.show_view(MenuView())
        
    def on_key_press(self, key, _modifiers):
        if key == arcade.key.U:
            self.window.show_view(UpgradeView())

class UpgradeView(arcade.View):
    """ View for the upgrade shop. """
    def __init__(self):
        super().__init__()
        self.game_manager = self.window.game_manager

    def on_draw(self):
        self.clear()
        arcade.draw_text("UPGRADE SHOP", self.window.width / 2, self.window.height - 100,
                         arcade.color.GREEN, font_size=60, anchor_x="center", font_name="Kenney Future")

        arcade.draw_text(f"Total Credits: {self.game_manager.total_credits}", self.window.width / 2, self.window.height - 180,
                         arcade.color.YELLOW, font_size=30, anchor_x="center", font_name="Kenney Pixel")
                         
        # --- Display Upgrades ---
        y_pos = self.window.height / 2 + 100
        
        # Speed Upgrade
        speed_cost = self.game_manager.get_upgrade_cost('speed')
        arcade.draw_text(f"1. Max Speed: {self.game_manager.base_max_speed:.1f}  |  Cost: {speed_cost}", 
                        self.window.width / 2, y_pos, arcade.color.WHITE, 24, anchor_x="center")
        
        # Acceleration Upgrade
        accel_cost = self.game_manager.get_upgrade_cost('acceleration')
        arcade.draw_text(f"2. Acceleration: {self.game_manager.base_acceleration:.2f}  |  Cost: {accel_cost}", 
                        self.window.width / 2, y_pos - 80, arcade.color.WHITE, 24, anchor_x="center")
        
        # Health Upgrade
        health_cost = self.game_manager.get_upgrade_cost('health')
        arcade.draw_text(f"3. Chassis (Health): {self.game_manager.base_health}  |  Cost: {health_cost}", 
                        self.window.width / 2, y_pos - 160, arcade.color.WHITE, 24, anchor_x="center")

        arcade.draw_text("Press number to purchase. Press ESC to return to Menu.", self.window.width / 2, 100,
                         arcade.color.GRAY, font_size=20, anchor_x="center")

    def on_key_press(self, key, _modifiers):
        if key == arcade.key.KEY_1:
            self.game_manager.purchase_upgrade('speed')
        elif key == arcade.key.KEY_2:
            self.game_manager.purchase_upgrade('acceleration')
        elif key == arcade.key.KEY_3:
            self.game_manager.purchase_upgrade('health')
        elif key == arcade.key.ESCAPE:
            self.window.show_view(MenuView())

def main():
    """ Main function to set up and run the game. """
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, fullscreen=FULLSCREEN, resizable=RESIZABLE)
    window.game_manager = GameManager() # Attach the manager to the window
    menu_view = MenuView()
    window.show_view(menu_view)
    arcade.run()

if __name__ == "__main__":
    main()