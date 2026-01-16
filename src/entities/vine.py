import pygame
import math
from src.core.interfaces import Updatable, Renderable
from src.constants import GROUND_Y

class Vine(pygame.sprite.Sprite, Updatable, Renderable):
    def __init__(self, x: int, length: int = 350):
        super().__init__()
        self.pivot = (x, 0) # Top of screen
        self.length = length
        self.angle = 0
        self.time = 0
        # Increased collision height to reach lower
        self.rect = pygame.Rect(x - 20, 0, 40, length + 50) 
        self.image = pygame.Surface((1, 1)) # Dummy surface
        self.image.set_alpha(0) # Invisible
        
    def update(self, dt: float) -> None:
        self.time += dt
        # Slightly faster and wider swing for gameplay
        self.angle = math.sin(self.time * 2.5) * 1.0 
        
        # Update rect to follow the vine tip for collision detection
        tip = self.get_tip_position()
        # Create a rect that encompasses the pivot and the tip, plus some padding
        min_x = min(self.pivot[0], tip[0]) - 20
        max_x = max(self.pivot[0], tip[0]) + 20
        min_y = min(self.pivot[1], tip[1])
        max_y = max(self.pivot[1], tip[1]) + 20
        
        self.rect = pygame.Rect(min_x, min_y, max_x - min_x, max_y - min_y)

    def render(self, surface: pygame.Surface) -> None:
        end_pos = self.get_tip_position()
        # Draw with a bit more thickness
        pygame.draw.line(surface, (120, 80, 40), self.pivot, end_pos, 4)
        # Draw a small knob at the end
        pygame.draw.circle(surface, (100, 70, 30), (int(end_pos[0]), int(end_pos[1])), 6)
        
        # Debug Rect
        # pygame.draw.rect(surface, (255, 0, 0), self.rect, 1)
        
    def get_tip_position(self):
        x = self.pivot[0] + math.sin(self.angle) * self.length
        y = self.pivot[1] + math.cos(self.angle) * self.length
        return (x, y)

    def on_collision(self, player) -> None:
        # Grab logic: Must be jumping/falling and near the tip
        tip_pos = self.get_tip_position()
        dist = math.hypot(player.rect.centerx - tip_pos[0], player.rect.centery - tip_pos[1])
        
        from src.entities.strategies import SwingStrategy
        if isinstance(player._current_strategy, SwingStrategy):
            return

        # If player is airborne and close to the tip of the vine
        # Increased tolerance to 75
        if not player.on_ground and dist < 75:
             player.set_strategy(SwingStrategy(self))
             # Play a subtle sound if available
             # am = AssetManager().load_sound(...)
