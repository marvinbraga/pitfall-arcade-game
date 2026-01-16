import pygame
from src.core.interfaces import GameState
from src.constants import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_JUNGLE_BG, COLOR_WHITE, GAME_TITLE

class MenuState(GameState):
    def __init__(self, game):
        self.game = game
        self.font_title = pygame.font.SysFont("arial", 48, bold=True)
        self.font_text = pygame.font.SysFont("arial", 24)
        
    def enter(self) -> None:
        pass
        
    def exit(self) -> None:
        pass

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                from src.states.playing_state import PlayingState
                self.game.change_state(PlayingState(self.game))
        
    def update(self, dt: float) -> None:
        pass
            
    def render(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_JUNGLE_BG)
        
        title = self.font_title.render(GAME_TITLE, True, COLOR_WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//3))
        surface.blit(title, title_rect)
        
        msg = self.font_text.render("Press ENTER to Start", True, COLOR_WHITE)
        msg_rect = msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        surface.blit(msg, msg_rect)
        
        info = self.font_text.render("Arrows to Move, SPACE to Jump", True, COLOR_WHITE)
        info_rect = info.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 40))
        surface.blit(info, info_rect)