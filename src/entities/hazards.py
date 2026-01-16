from abc import ABC, abstractmethod
import pygame
from src.core.interfaces import Updatable, Renderable
from src.constants import COLOR_BG, COLOR_WATER, COLOR_WALL, GROUND_Y

class Hazard(pygame.sprite.Sprite, Updatable, Renderable):
    def __init__(self, x: int, width: int, h_type: str):
        super().__init__()
        self.type = h_type
        # Default rect, should be overridden
        self.rect = pygame.Rect(x, GROUND_Y, width, 10)
        self.image = pygame.Surface((width, 10))
        
    def update(self, dt: float) -> None:
        pass
        
    def render(self, surface: pygame.Surface) -> None:
        surface.blit(self.image, self.rect)
        
    @abstractmethod
    def on_collision(self, player) -> None:
        pass

class Pit(Hazard):
    def __init__(self, x: int, width: int):
        super().__init__(x, width, "pit")
        self.rect = pygame.Rect(x, GROUND_Y, width, 150) # Deep pit
        self.image = pygame.Surface((width, 150))
        self.image.fill(COLOR_BG) # Looks like a hole
        
    def on_collision(self, player) -> None:
        # Pits are handled by gravity usually, but if we need instant death trigger:
        # In Pitfall, you fall.
        pass

class Lake(Hazard):
    def __init__(self, x: int, width: int):
        super().__init__(x, width, "lake")
        self.rect = pygame.Rect(x, GROUND_Y + 20, width, 20) 
        
        am = AssetManager()
        self.tile1 = am.load_image("water_1", "assets/images/water_1.png")
        self.tile2 = am.load_image("water_2", "assets/images/water_2.png")
        
        self.timer = 0
        self.current_frame = 0
        self.width = width
        
        self.update_image()
        
    def update(self, dt: float) -> None:
        self.timer += dt
        if self.timer > 0.2: # Animate every 200ms
            self.timer = 0
            self.current_frame = (self.current_frame + 1) % 2
            self.update_image()
            
    def update_image(self):
        tile = self.tile1 if self.current_frame == 0 else self.tile2
        self.image = pygame.Surface((self.width, 20), pygame.SRCALPHA)
        tile_width = tile.get_width()
        
        for i in range(0, self.width, tile_width):
            self.image.blit(tile, (i, 2))

    def on_collision(self, player) -> None:
        player.die()

from src.utils.asset_manager import AssetManager

class Wall(Hazard):
    def __init__(self, x: int):
        super().__init__(x, 32, "wall")
        self.rect = pygame.Rect(x, GROUND_Y, 32, 128)
        
        am = AssetManager()
        self.image = am.load_image("wall", "assets/images/wall.png")
        # Ensure sprite matches rect if needed, typically wall.png is 32x32 scaled.
        # If wall.png is 32x32, we might tile it or scale it.
        # For simplicity, scaling to fit the rect
        self.image = pygame.transform.scale(self.image, (32, 128))
        
    def on_collision(self, player) -> None:
        # Stop player
        if player.velocity.x > 0:
            player.rect.right = self.rect.left
        elif player.velocity.x < 0:
            player.rect.left = self.rect.right
