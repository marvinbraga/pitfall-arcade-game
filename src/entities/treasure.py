from src.utils.asset_manager import AssetManager
import pygame
from src.core.interfaces import Updatable, Renderable
from src.constants import GROUND_Y

class Treasure(pygame.sprite.Sprite, Updatable, Renderable):
    def __init__(self, x: int, value: int, t_type: str):
        super().__init__()
        self.rect = pygame.Rect(x, GROUND_Y - 30, 32, 20)
        self.value = value
        self.type = t_type
        
        am = AssetManager()
        # Map types to sprites (we'll reuse gold_bar or generate more)
        if t_type == "money_bag":
            # Using gold as placeholder or we can generate a bag
            self.image = am.load_image("treasure_gold", "assets/images/treasure_gold.png")
        else:
            self.image = am.load_image("treasure_gold", "assets/images/treasure_gold.png")
            
        # Color tinting based on value/type for variety
        if t_type == "silver":
            self.image = self.image.copy()
            self.image.fill((200, 200, 200), special_flags=pygame.BLEND_RGB_MULT)
        elif t_type == "diamond":
            self.image = self.image.copy()
            self.image.fill((150, 200, 255), special_flags=pygame.BLEND_RGB_MULT)
        
    def update(self, dt: float) -> None:
        pass
        
    def render(self, surface: pygame.Surface) -> None:
        surface.blit(self.image, self.rect)
        
    def on_collision(self, player) -> None:
        from src.core.events import GameEvents
        from src.utils.asset_manager import AssetManager
        
        GameEvents().notify("SCORE_CHANGED", {"amount": self.value})
        AssetManager().load_sound("pickup", "assets/sounds/pickup.wav").play()
        self.kill()