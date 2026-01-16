from typing import Tuple

# Screen Dimensions
SCREEN_WIDTH: int = 800
SCREEN_HEIGHT: int = 600
FPS: int = 60

# Physics
GRAVITY: float = 800.0  # pixels/s^2
PLAYER_SPEED: float = 200.0 # pixels/s
JUMP_SPEED: float = -450.0 # pixels/s initial jump velocity
LADDER_SPEED: float = 100.0

# Colors
COLOR_BG: Tuple[int, int, int] = (0, 0, 0)
COLOR_JUNGLE_BG: Tuple[int, int, int] = (75, 125, 40)
COLOR_GROUND: Tuple[int, int, int] = (180, 150, 80)
COLOR_WATER: Tuple[int, int, int] = (45, 80, 140)
COLOR_HARRY: Tuple[int, int, int] = (50, 100, 50)
COLOR_WHITE: Tuple[int, int, int] = (255, 255, 255)
COLOR_RED: Tuple[int, int, int] = (200, 50, 50)
COLOR_LOG: Tuple[int, int, int] = (100, 60, 20)
COLOR_WALL: Tuple[int, int, int] = (100, 40, 20)

# Game Title
GAME_TITLE: str = "Pitfall! Clone"

# Dimensions
GROUND_Y: int = 450
LADDER_WIDTH: int = 40
PLAYER_WIDTH: int = 32
PLAYER_HEIGHT: int = 64