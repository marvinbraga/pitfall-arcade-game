import pygame
from src.core.interfaces import GameState
from src.entities.player import Player
from src.world.world_manager import WorldManager
from src.constants import SCREEN_WIDTH, GROUND_Y, COLOR_JUNGLE_BG, PLAYER_WIDTH, SCREEN_HEIGHT
from src.ui.hud import HUD
from src.core.events import GameEvents

class PlayingState(GameState):
    def __init__(self, game):
        self.game = game
        self.player = Player(100, GROUND_Y - 64)
        self.world_manager = WorldManager()
        self.hud = HUD()
        self.respawn_timer = 0
        
        # Register HUD as observer
        GameEvents().add_observer(self.hud)
        
    def enter(self) -> None:
        pass
        
    def exit(self) -> None:
        GameEvents().remove_observer(self.hud)

    def handle_event(self, event: pygame.event.Event) -> None:
        pass
        
    def update(self, dt: float) -> None:
        self.hud.update(dt)
        
        if self.player.is_dead:
            self.respawn_timer += dt
            if self.respawn_timer > 2.0:
                self.respawn_player()
            return
            
        self.player.update(dt)
        self.world_manager.update(dt)
        
        # Screen Transitions
        if self.player.position.x > SCREEN_WIDTH:
            self.world_manager.switch_screen(1)
            self.player.position.x = 0
            self.player.rect.x = 0
        elif self.player.position.x < -PLAYER_WIDTH:
            self.world_manager.switch_screen(-1)
            self.player.position.x = SCREEN_WIDTH - PLAYER_WIDTH
            self.player.rect.x = SCREEN_WIDTH - PLAYER_WIDTH
            
        # Collision Logic delegated to WorldManager
        self.world_manager.check_collisions(self.player)

    def respawn_player(self):
        if self.player.lives > 0:
            self.player.respawn(100, GROUND_Y - 64)
            self.respawn_timer = 0
            self.world_manager.load_screen(self.world_manager.current_screen_id)
        else:
            from src.states.game_over_state import GameOverState
            self.game.change_state(GameOverState(self.game, self.hud.score))

    def render(self, surface: pygame.Surface) -> None:
        self.draw_jungle_background(surface)
        
        # Draw World (Terrain + Entities)
        self.world_manager.render(surface)
        self.player.render(surface)
        self.hud.render(surface)
        
        if self.player.is_dead:
             font = pygame.font.SysFont("arial", 32)
             msg = font.render("YOU DIED", True, (255, 0, 0))
             surface.blit(msg, (SCREEN_WIDTH//2 - 60, SCREEN_HEIGHT//2))

    def draw_jungle_background(self, surface: pygame.Surface):
        from src.utils.asset_manager import AssetManager
        am = AssetManager()
        
        # 1. Sky Gradient (Dark Blue/Green to Black)
        # Create a surface for sky if not cached, or just fill for performance
        surface.fill((20, 40, 30)) # Deep forest dark green
        
        # 2. Draw Trees using Textures
        trunk_tex = am.load_image("tree_trunk", "assets/images/tree_trunk.png")
        leaves_tex = am.load_image("tree_leaves", "assets/images/tree_leaves.png")
        
        # Draw a repetitive pattern of trees
        # Spacing: 80px
        for x in range(-20, SCREEN_WIDTH, 80):
            # Trunk (Stretch height)
            trunk_h = GROUND_Y - 50
            scaled_trunk = pygame.transform.scale(trunk_tex, (40, trunk_h))
            surface.blit(scaled_trunk, (x + 20, 50))
            
        # Canopy (Top area - tile leaves)
        for x in range(0, SCREEN_WIDTH, 64):
            for y in range(0, 150, 64):
                surface.blit(leaves_tex, (x, y))
                
        # Bottom of canopy shadow
        pygame.draw.rect(surface, (20, 50, 20), (0, 140, SCREEN_WIDTH, 20))