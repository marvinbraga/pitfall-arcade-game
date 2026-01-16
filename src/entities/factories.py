from abc import ABC, abstractmethod
from src.entities.hazards import Pit, Lake, Wall, Hazard
from src.entities.enemies import Scorpion, Log, Cobra, Crocodile, Enemy
from src.entities.behaviors import PatrolBehavior, RollingBehavior, StaticThreatBehavior
from src.constants import GROUND_Y

class HazardFactory(ABC):
    @abstractmethod
    def create_hazard(self, h_type: str, x: int, width: int = 0) -> Hazard:
        pass

class StaticHazardFactory(HazardFactory):
    def create_hazard(self, h_type: str, x: int, width: int = 0) -> Hazard:
        if h_type == "pit":
            return Pit(x, width)
        elif h_type == "lake":
            return Lake(x, width)
        elif h_type == "wall":
            return Wall(x)
        elif h_type == "fire":
            # Fire is deadly, reusable Lake logic with red color
            # We can create a specific Fire class later if needed for distinct visuals
            fire = Lake(x, 40)
            # Re-color for fire
            fire.image.fill((255, 50, 0))
            # Fire is usually on the ground, not sunken like water
            fire.rect.y = GROUND_Y - 10 
            return fire
        else:
            raise ValueError(f"Unknown hazard type: {h_type}")

class EnemyFactory:
    def create_enemy(self, e_type: str, x: int) -> Enemy:
        if e_type == "scorpion":
            behavior = PatrolBehavior(speed=50, min_x=x-100, max_x=x+100)
            return Scorpion(x, behavior)
        elif e_type == "log":
            behavior = RollingBehavior(speed=-150)
            return Log(x, behavior)
        elif e_type == "cobra":
            behavior = StaticThreatBehavior()
            return Cobra(x, behavior)
        elif e_type == "crocodile":
            behavior = StaticThreatBehavior()
            return Crocodile(x, behavior)
        else:
            raise ValueError(f"Unknown enemy type: {e_type}")