import sys
import os

# Ensure src is in python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.game import Game
from src.states.menu_state import MenuState

def main():
    game = Game()
    game.change_state(MenuState(game))
    game.run()

if __name__ == "__main__":
    main()
