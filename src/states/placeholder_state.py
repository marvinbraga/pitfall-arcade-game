import pygame
from src.core.interfaces import GameState
from src.constants import COLOR_WHITE, GAME_TITLE

class PlaceholderState(GameState):
    """
    A temporary state to verify the game loop and rendering.
    """
    def __init__(self):
        self.font = pygame.font.SysFont("arial", 24)
        self.text_surf = self.font.render("Pitfall! Clone - Phase 1 Complete", True, COLOR_WHITE)
        self.subtext_surf = self.font.render("Game Loop Running @ 60 FPS", True, COLOR_WHITE)
        
    def enter(self) -> None:
        print("Entered Placeholder State")
        
    def exit(self) -> None:
        print("Exiting Placeholder State")
    
    def handle_event(self, event: pygame.event.Event) -> None:
        pass
        
    def update(self, dt: float) -> None:
        # Logic updates would go here
        pass
        
    def render(self, surface: pygame.Surface) -> None:
        # Draw the text centered
        text_rect = self.text_surf.get_rect(center=(surface.get_width() // 2, surface.get_height() // 2 - 20))
        subtext_rect = self.subtext_surf.get_rect(center=(surface.get_width() // 2, surface.get_height() // 2 + 20))
        
        surface.blit(self.text_surf, text_rect)
        surface.blit(self.subtext_surf, subtext_rect)