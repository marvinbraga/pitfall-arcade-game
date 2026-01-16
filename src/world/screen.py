import pygame
from src.core.interfaces import Renderable, Updatable
from src.constants import SCREEN_WIDTH, GROUND_Y, COLOR_GROUND, COLOR_WATER, COLOR_BG

class Screen(Renderable, Updatable):
    def __init__(self, screen_id: int):
        self.screen_id = screen_id
        self.terrain_elements = []  # List of tuples/rects or objects
        self.hazards = pygame.sprite.Group()
        self.entities = pygame.sprite.Group()
        self.walls = [] # For underground

    def update(self, dt: float) -> None:
        self.hazards.update(dt)
        self.entities.update(dt)

    def render(self, surface: pygame.Surface) -> None:
        from src.utils.asset_manager import AssetManager
        ground_tex = AssetManager().load_image("ground_tex", "assets/images/ground_tex.png")
        
        # Draw static terrain
        for element in self.terrain_elements:
             # element: type, rect, color
             etype, rect, color = element
             
             if etype == 'ground':
                 # Tile the ground texture
                 for x in range(rect.x, rect.right, 32):
                     for y in range(rect.y, rect.bottom, 32):
                         # Clip if necessary (simple blit for now)
                         surface.blit(ground_tex, (x, y))
             else:
                 # Draw Pits/Water backgrounds as flat color (they will be covered by Hazard entities usually)
                 pygame.draw.rect(surface, color, rect)
        
        # Draw hazards and entities
        for hazard in self.hazards:
            hazard.render(surface) # Assuming they are Renderable
        
        for entity in self.entities:
            entity.render(surface)
