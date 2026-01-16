import random

# MAP GENERATION
# Fixed seed is used, but now we manually design the start for better flow.

# Legend:
# S = Simple (Trees)
# L = Logs (Rolling logs)
# P = Pit (Hole + Vine)
# W = Water (Lake + Cobra)
# F = Fire
# C = Crocodiles
# M = Maze/Wall (Future use, treating as simple for now)

# Manual Sequence (First 24 screens - The "Tutorial" & "Level 1")
STARTING_SEQUENCE = [
    "simple", # 0: Safe start
    "logs",   # 1: Learn to jump rolling objects
    "simple", # 2: Breather
    "pit",    # 3: Learn to use Vine
    "simple", # 4: Breather
    "water",  # 5: Learn to avoid water/cobra
    "simple", # 6
    "fire",   # 7: Learn to jump static hazards
    "logs",   # 8
    "pit",    # 9: Vine again
    "crocs",  # 10: Harder water crossing
    "simple",
    "logs",
    "water",
    "pit",
    "fire",
    "simple",
    "crocs",
    "pit",    # 19
    "logs",
    "simple",
    "fire",
    "water",
    "simple", # 24
]

# Procedural sequence for the rest (25-255)
# We use a local Random instance to ensure this sequence NEVER changes
# regardless of what happens elsewhere in the code.
rng = random.Random(1982) # Year Pitfall was released

REST_OF_MAP = []
TYPES = ["simple", "pit", "water", "fire", "logs", "crocs"]

for _ in range(256 - len(STARTING_SEQUENCE)):
    # Weighted choice
    # Simple screens should be frequent to allow running
    # Pits and Crocs should be paced
    choice = rng.choices(
        TYPES, 
        weights=[30, 15, 15, 15, 15, 10], # % chance
        k=1
    )[0]
    REST_OF_MAP.append(choice)

FULL_MAP = STARTING_SEQUENCE + REST_OF_MAP

def get_screen_type(screen_id: int) -> str:
    return FULL_MAP[screen_id % 256]