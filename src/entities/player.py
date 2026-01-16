from src.entities.strategies import StandStrategy, RunStrategy, JumpStrategy
from src.constants import COLOR_HARRY, PLAYER_WIDTH, PLAYER_HEIGHT, GROUND_Y, SCREEN_WIDTH

# ... previous imports ...
# Need to update Player to include 'die' method and 'lives'

import pygame
from src.core.interfaces import Updatable, Renderable
from src.entities.strategies import StandStrategy, RunStrategy, JumpStrategy, SwingStrategy
from src.constants import COLOR_HARRY, PLAYER_WIDTH, PLAYER_HEIGHT, GROUND_Y, SCREEN_WIDTH

from src.utils.asset_manager import AssetManager

class Player(Updatable, Renderable):
    def __init__(self, x: float, y: float):
        self.rect = pygame.Rect(x, y, 32, 36) # Adjusted to sprite size
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.on_ground = False
        self.lives = 3
        self.is_dead = False
        
        # Load Sprites
        am = AssetManager()
        self.sprite_idle = am.load_image("harry_idle", "assets/images/harry_idle.png")
        self.sprite_run1 = am.load_image("harry_run1", "assets/images/harry_run1.png")
        self.sprite_run2 = am.load_image("harry_run2", "assets/images/harry_run2.png")
        
        self.animation_timer = 0
        self.current_frame = 0
        
        # Strategies
        self.stand_strategy = StandStrategy()
        self.run_strategy = RunStrategy()
        self.jump_strategy = JumpStrategy()
        
        self._current_strategy = self.stand_strategy

    def set_strategy(self, strategy):
        self._current_strategy = strategy

    def update(self, dt: float) -> None:
        if self.is_dead:
            return 
            
        keys = pygame.key.get_pressed()
        self._current_strategy.handle_input(self, keys)
        self._current_strategy.move(self, dt)
        
        # Apply velocity
        self.position += self.velocity * dt
        self.rect.x = int(self.position.x)
        self.rect.y = int(self.position.y)
        
        # Animation Logic
        if abs(self.velocity.x) > 0:
            self.animation_timer += dt
            if self.animation_timer > 0.1: # 100ms per frame
                self.animation_timer = 0
                self.current_frame = (self.current_frame + 1) % 2
        else:
            self.current_frame = 0

        # Screen Wrapping
        if self.rect.right < 0:
            self.rect.left = SCREEN_WIDTH
            self.position.x = self.rect.x
        elif self.rect.left > SCREEN_WIDTH:
            self.rect.right = 0
            self.position.x = self.rect.x

    def render(self, surface: pygame.Surface) -> None:
        if self.is_dead:
             return
             
        # Shadow
        if self.on_ground:
            shadow_rect = pygame.Rect(self.rect.x + 4, self.rect.bottom - 4, 24, 8)
            s_surf = pygame.Surface((24, 8), pygame.SRCALPHA)
            pygame.draw.ellipse(s_surf, (0, 0, 0, 80), (0, 0, 24, 8))
            surface.blit(s_surf, shadow_rect)

        # Select Sprite
        if abs(self.velocity.x) > 0:
            img = self.sprite_run1 if self.current_frame == 0 else self.sprite_run2
        else:
            img = self.sprite_idle
            
        # Flip if facing left
        if self.velocity.x < 0:
            img = pygame.transform.flip(img, True, False)
            
        surface.blit(img, self.rect)
        
    def die(self):
        if not self.is_dead:
            print("Player Died!")
            self.lives -= 1
            self.is_dead = True
            self.velocity = pygame.Vector2(0,0)
            
            from src.utils.asset_manager import AssetManager
            am = AssetManager()
            snd = am.load_sound("die", "assets/sounds/die.wav")
            snd.play()
            
            from src.core.events import GameEvents
            GameEvents().notify("PLAYER_DIED", {"lives": self.lives})
            
    def respawn(self, x: float, y: float):
        self.is_dead = False
        self.position = pygame.Vector2(x, y)
        self.rect.topleft = (x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.set_strategy(self.stand_strategy)