import pygame
from src.core.interfaces import GameState
from src.constants import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_BG, COLOR_WHITE

class GameOverState(GameState):
    def __init__(self, game, score: int):
        self.game = game
        self.score = score
        self.font_title = pygame.font.SysFont("arial", 48, bold=True)
        self.font_text = pygame.font.SysFont("arial", 24)
        
    def enter(self) -> None:
        pass
        
    def exit(self) -> None:
        pass

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                from src.states.menu_state import MenuState
                self.game.change_state(MenuState(self.game))
        
    def update(self, dt: float) -> None:
        pass
            
    def render(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_BG)
        
        title = self.font_title.render("GAME OVER", True, (255, 0, 0))
        title_rect = title.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//3))
        surface.blit(title, title_rect)
        
        score_msg = self.font_text.render(f"Final Score: {self.score}", True, COLOR_WHITE)
        score_rect = score_msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        surface.blit(score_msg, score_rect)
        
        msg = self.font_text.render("Press ENTER to Return to Menu", True, COLOR_WHITE)
        msg_rect = msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 60))
        surface.blit(msg, msg_rect)