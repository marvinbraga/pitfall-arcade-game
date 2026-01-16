import pygame
import sys
from src.constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, GAME_TITLE, COLOR_BG
from src.core.interfaces import GameState

class Game:
    """
    Main Game class encapsulating the Pygame loop and state management.
    """
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(GAME_TITLE)
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.current_state: GameState = None
        
    def change_state(self, new_state: GameState):
        if self.current_state:
            self.current_state.exit()
        self.current_state = new_state
        self.current_state.enter()
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # Dispatch events to current state if needed
            if self.current_state:
                self.current_state.handle_event(event)

    def update(self, dt: float):
        if self.current_state:
            self.current_state.update(dt)

    def render(self):
        self.screen.fill(COLOR_BG)
        
        if self.current_state:
            self.current_state.render(self.screen)
            
        pygame.display.flip()

    def run(self):
        """Main Game Loop"""
        print("Game started.")
        while self.running:
            # Calculate delta time (seconds)
            dt = self.clock.tick(FPS) / 1000.0
            
            self.handle_events()
            self.update(dt)
            self.render()
            
        self.quit()

    def quit(self):
        print("Game exiting.")
        pygame.quit()
        sys.exit()
