import pygame
from src.core.observer import Observer
from src.constants import SCREEN_WIDTH, COLOR_WHITE

class HUD(Observer):
    def __init__(self):
        self.score = 2000 # Pitfall starts with 2000
        self.time_left = 20 * 60 # 20 minutes in seconds
        self.lives = 3
        self.screen_id = 0
        self.font = pygame.font.SysFont("monospace", 24, bold=True)
        self.label_font = pygame.font.SysFont("monospace", 16)
        
    def on_notify(self, event_name: str, event_data: dict) -> None:
        if event_name == "SCORE_CHANGED":
            self.score += event_data.get("amount", 0)
        elif event_name == "PLAYER_DIED":
            self.lives = event_data.get("lives", self.lives)
            self.score -= 100 # Penalty for dying usually, or falling in pit
        elif event_name == "LIVES_CHANGED":
             self.lives = event_data.get("lives", self.lives)
        elif event_name == "SCREEN_CHANGED":
             self.screen_id = event_data.get("screen_id", 0)
            
    def update(self, dt: float):
        self.time_left -= dt
        if self.time_left < 0: self.time_left = 0
        
    def render(self, surface: pygame.Surface):
        # Top Bar Background (Classic Atari Grey/Black bar)
        pygame.draw.rect(surface, (40, 40, 40), (0, 0, SCREEN_WIDTH, 60))
        pygame.draw.line(surface, (200, 200, 200), (0, 60), (SCREEN_WIDTH, 60), 2)
        
        # 1. SCORE (Top Left)
        score_lbl = self.label_font.render("SCORE", True, (150, 150, 150))
        score_val = self.font.render(f"{self.score:06}", True, COLOR_WHITE)
        surface.blit(score_lbl, (20, 5))
        surface.blit(score_val, (20, 25))
        
        # 2. TIME (Top Center)
        minutes = int(self.time_left // 60)
        seconds = int(self.time_left % 60)
        time_lbl = self.label_font.render("TIME", True, (150, 150, 150))
        time_val = self.font.render(f"{minutes:02}:{seconds:02}", True, COLOR_WHITE)
        
        center_x = SCREEN_WIDTH // 2
        surface.blit(time_lbl, (center_x - 20, 5))
        surface.blit(time_val, (center_x - 35, 25))
        
        # 3. LIVES (Top Right)
        # Draw visual lives (diamonds/heads)
        lives_lbl = self.label_font.render("HARRYS", True, (150, 150, 150))
        surface.blit(lives_lbl, (SCREEN_WIDTH - 150, 5))
        
        for i in range(self.lives):
            pygame.draw.rect(surface, (50, 160, 50), (SCREEN_WIDTH - 150 + (i * 20), 30, 10, 15))
            
        # 4. SCREEN ID (Very Right)
        screen_lbl = self.label_font.render("SCREEN", True, (150, 150, 150))
        screen_val = self.font.render(f"{self.screen_id:03}", True, (200, 200, 100)) # Goldish
        surface.blit(screen_lbl, (SCREEN_WIDTH - 80, 5))
        surface.blit(screen_val, (SCREEN_WIDTH - 80, 25))
