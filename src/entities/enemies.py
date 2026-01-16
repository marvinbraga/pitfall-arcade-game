from abc import ABC, abstractmethod
import pygame
from src.core.interfaces import Updatable, Renderable
from src.entities.behaviors import AIBehavior
from src.constants import GROUND_Y, COLOR_RED, COLOR_LOG, COLOR_WHITE

from src.utils.asset_manager import AssetManager

class Enemy(pygame.sprite.Sprite, Updatable, Renderable):
    def __init__(self, x: int, y: int, width: int, height: int, behavior: AIBehavior, sprite_name: str, sprite_path: str):
        super().__init__()
        self.position = pygame.Vector2(x, y)
        self.behavior = behavior
        self.rect = pygame.Rect(x, y, width, height)
        
        am = AssetManager()
        self.image = am.load_image(sprite_name, sprite_path)
        self.original_image = self.image # Store for flipping
        
        self.damage = 1 
        
    def update(self, dt: float) -> None:
        last_x = self.position.x
        self.behavior.update(self, dt)
        self.rect.x = int(self.position.x)
        self.rect.y = int(self.position.y)
        
        # Simple Sprite Flipping based on movement direction
        if self.position.x > last_x:
            self.image = pygame.transform.flip(self.original_image, True, False)
        elif self.position.x < last_x:
            self.image = self.original_image
        
    def render(self, surface: pygame.Surface) -> None:
        # Hitbox Debug (Optional)
        # pygame.draw.rect(surface, (255, 0, 0), self.rect, 1)
        surface.blit(self.image, self.rect)
        
    def on_collision(self, player) -> None:
        # Reduced Hitbox logic for fairness
        # Create a smaller rect for collision check relative to the sprite
        hit_rect = self.rect.inflate(-10, -5) # Shrink width by 10, height by 5
        if hit_rect.colliderect(player.rect):
             player.die()

class Scorpion(Enemy):
    def __init__(self, x: int, behavior: AIBehavior):
        # Moved to surface (GROUND_Y - 20) to be a valid threat in this version
        super().__init__(x, GROUND_Y - 20, 32, 20, behavior, "scorpion", "assets/images/scorpion.png") 

class Log(Enemy):
    def __init__(self, x: int, behavior: AIBehavior):
        super().__init__(x, GROUND_Y - 24, 32, 24, behavior, "log", "assets/images/log.png")
        self.damage = 0
        
    def on_collision(self, player) -> None:
        player.die()

class Cobra(Enemy):
    def __init__(self, x: int, behavior: AIBehavior):
        super().__init__(x, GROUND_Y - 20, 32, 20, behavior, "cobra", "assets/images/cobra.png")

class Crocodile(Enemy):
    def __init__(self, x: int, behavior: AIBehavior):
        super().__init__(x, GROUND_Y + 10, 32, 20, behavior, "crocodile", "assets/images/crocodile.png")
        # Crocs are in water, so slightly lower Y than ground usually, or at water surface
        # Water rect is GROUND_Y + 10.
        self.rect.y = GROUND_Y + 12 # Adjusted for visual fit
        
    def on_collision(self, player) -> None:
        # In real Pitfall, you can stand on their head if mouth closed.
        # For this version, let's keep it simple: It kills you.
        # Or add mouth state logic later.
        player.die()
